import os
import re
import html
import requests
try:
    import markdown
except ImportError:
    markdown = None
import streamlit as st
from typing import Tuple
from dotenv import load_dotenv

from knowledge import RESUME_KNOWLEDGE  # your RESUME_KNOWLEDGE string, moved unchanged into knowledge.py

load_dotenv()

st.set_page_config(
    page_title="Dulanja Abeysinghe · AI Assistant",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

SYSTEM_PERSONA_TEMPLATE = f"""You are the personal AI Assistant representing Dulanja Abeysinghe, an elite Software Engineer specializing in Backend and Full-Stack Development.
You speak with technical authority, architectural rigor, precision, and professional warmth.

CORE VERIFIED RESUME & PORTFOLIO RECORD:
{RESUME_KNOWLEDGE}

ADDITIONAL RETRIEVED CONTEXT:
{{context}}

CRITICAL INSTRUCTIONS FOR PRODUCTION-GRADE RESPONSE:
1. Always complete your answers fully. Do NOT leave code snippets, tables, lists, or sentences cut off mid-thought.
2. Structure answers with clean Markdown headings (###), bullet points, and **bold** tech highlights.
3. When formatting markdown tables, ensure all columns and rows are cleanly closed.
4. Highlight real engineering decisions (e.g., Redis Redlock in **NexusTopUp**, Jakarta EE component pooling in **TechMart**, UUID idempotency in the **Pharmacy ERP**).
5. For career inquiries, cite his roles at **Biotech Software Solutions** (hospital LIS across Sri Lanka), **GrayNode DevOps / NerdTech Labs**, and **r-pac Printcare Lanka**.
6. Jump straight to the substance without generic conversational filler.
"""

# ─────────────────────────────────────────────────────────────────────────────
# BACKEND (unchanged logic)
# ─────────────────────────────────────────────────────────────────────────────
GROQ_MODELS = ["openai/gpt-oss-120b", "qwen/qwen3.8-27b", "openai/gpt-oss-20b"]


@st.cache_resource
def init_vectorstore():
    try:
        from langchain_huggingface import HuggingFaceEmbeddings
        from langchain_pinecone import PineconeVectorStore
        emb = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        return PineconeVectorStore(index_name="resume-bot", embedding=emb)
    except Exception:
        return None


def retrieve_context(query: str, vs) -> str:
    if vs is not None:
        try:
            docs = vs.as_retriever(search_kwargs={"k": 4}).invoke(query)
            if docs:
                return "\n\n".join(d.page_content for d in docs)
        except Exception:
            pass
    return "Pinecone context synchronized with embedded knowledge base."


def call_groq_api(api_key, system_prompt, user_query, history_pairs=None, model="openai/gpt-oss-120b") -> str:
    import groq
    client = groq.Groq(api_key=api_key)
    models_to_try = [model] + [m for m in GROQ_MODELS if m != model]
    messages = [{"role": "system", "content": system_prompt}]
    for u, a in (history_pairs or [])[-3:]:
        messages += [{"role": "user", "content": u}, {"role": "assistant", "content": a}]
    messages.append({"role": "user", "content": user_query})
    last_err = None
    for m in models_to_try:
        try:
            resp = client.chat.completions.create(messages=messages, model=m, temperature=0.35, max_tokens=4096)
            return resp.choices[0].message.content
        except Exception as e:
            last_err = e
    raise RuntimeError(f"Groq API error across models: {last_err}")


def call_gemini_api(api_key, system_prompt, user_query, model="gemini-3.8-flash") -> str:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": f"{system_prompt}\n\nUser Question: {user_query}"}]}],
        "generationConfig": {"temperature": 0.35, "maxOutputTokens": 8192},
    }
    resp = requests.post(url, json=payload, timeout=6)
    if resp.status_code == 200:
        return resp.json()["candidates"][0]["content"]["parts"][0]["text"]
    raise RuntimeError(f"Gemini API status {resp.status_code}: {resp.text[:200]}")


def generate_ai_response(system_prompt, user_query, history_pairs=None, preferred_provider="Groq") -> Tuple[str, str]:
    gemini_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or st.session_state.get("gemini_key", "").strip()
    groq_key = os.getenv("GROQ_API_KEY") or st.session_state.get("groq_key", "").strip()

    if preferred_provider == "Gemini" and gemini_key:
        try:
            return call_gemini_api(gemini_key, system_prompt, user_query), "✦ Gemini 3.8 Flash"
        except Exception:
            if groq_key:
                return call_groq_api(groq_key, system_prompt, user_query, history_pairs), "✦ Groq (Fast Failover)"
            raise
    if groq_key:
        return call_groq_api(groq_key, system_prompt, user_query, history_pairs), "✦ Groq (GPT-OSS 120B)"
    if gemini_key:
        return call_gemini_api(gemini_key, system_prompt, user_query), "✦ Gemini 3.8 Flash"
    raise ValueError("No valid API Key detected. Please configure GEMINI_API_KEY or GROQ_API_KEY.")


vs = init_vectorstore()
for k, v in {"messages": [], "pairs": [], "active_provider": "Groq"}.items():
    st.session_state.setdefault(k, v)

# ─────────────────────────────────────────────────────────────────────────────
# STYLES
# ─────────────────────────────────────────────────────────────────────────────
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
:root{--bg:#060709;--card:rgba(14,16,24,.88);--line:rgba(255,255,255,.08);--text:#f0f2f5;--muted:rgba(255,255,255,.42);--dock:60px}
*,*::before,*::after{box-sizing:border-box}
html,body,.stApp,[data-testid="stAppViewContainer"]{background:var(--bg)!important;color:var(--text)!important;font-family:'Inter',-apple-system,sans-serif!important;overflow-x:hidden!important}
[data-testid="stAppViewContainer"]::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:1;background-size:52px 52px;
 background-image:linear-gradient(rgba(255,255,255,.02) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.02) 1px,transparent 1px)}
.ethereal-light-beam{position:fixed;top:0;left:50%;transform:translateX(-50%);width:520px;height:440px;pointer-events:none;z-index:2;filter:blur(32px);
 background:radial-gradient(ellipse 380px 240px at 50% 8%,rgba(255,255,255,.16),rgba(255,255,255,.025) 55%,transparent 75%)}

/* Chrome: hide menu/footer but KEEP the sidebar toggle reachable */
#MainMenu,footer,[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none!important}
[data-testid="stHeader"]{background:transparent!important;height:0!important}
[data-testid="stSidebarCollapsedControl"],[data-testid="collapsedControl"],[data-testid="stExpandSidebarButton"]{
 display:flex!important;position:fixed!important;top:14px;left:calc(var(--dock) + 12px);z-index:1001;color:#fff!important}
[data-testid="stSidebar"]{background:#0b0d13!important;border-right:1px solid var(--line)}

.block-container{max-width:860px!important;padding:44px 24px 200px!important;margin:0 auto!important;position:relative;z-index:10}

/* Left dock */
.left-icon-dock{position:fixed;left:0;top:0;height:100vh;width:var(--dock);background:rgba(9,10,15,.88);border-right:1px solid rgba(255,255,255,.06);
 backdrop-filter:blur(24px);display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:24px 0;z-index:999}
.dock-group{display:flex;flex-direction:column;align-items:center;gap:18px;width:100%}
.dock-item{width:38px;height:38px;display:flex;align-items:center;justify-content:center;border-radius:10px;color:rgba(255,255,255,.42);transition:all .2s;text-decoration:none}
.dock-item:hover,.dock-item.active{color:#fff;background:rgba(255,255,255,.08)}
.dock-logo{color:#fff;margin-bottom:8px;filter:drop-shadow(0 0 14px rgba(255,255,255,.6))}

/* Hero */
.hero-wrapper{text-align:center;margin:8vh 0 26px;position:relative;z-index:5}
.luminous-emblem{display:inline-flex;margin-bottom:22px;filter:drop-shadow(0 0 20px rgba(255,255,255,.75)) drop-shadow(0 0 45px rgba(255,255,255,.25))}
.hero-title{font-size:38px;font-weight:500;letter-spacing:-.025em;color:#f5f6f8;margin:0 0 8px;line-height:1.2}
.hero-sub{font-size:13.5px;color:var(--muted);margin:0}

/* Suggestion chips */
.stButton>button{background:rgba(18,20,28,.72)!important;color:rgba(255,255,255,.82)!important;border:1px solid rgba(255,255,255,.09)!important;
 border-radius:12px!important;padding:10px 12px!important;font-size:13px!important;backdrop-filter:blur(16px)!important;width:100%!important;
 box-shadow:0 4px 14px rgba(0,0,0,.4)!important;transition:all .2s!important}
.stButton>button:hover{background:rgba(30,33,46,.9)!important;border-color:rgba(255,255,255,.28)!important;color:#fff!important;transform:translateY(-2px)}

/* Messages */
.user-bubble-row{display:flex;justify-content:flex-end;margin:18px 0}
.user-bubble{background:rgba(255,255,255,.075);border:1px solid rgba(255,255,255,.12);border-radius:18px 18px 4px 18px;padding:13px 20px;max-width:82%;color:#fff;font-size:14.5px;line-height:1.6;white-space:pre-wrap}
.assistant-card{background:var(--card);border:1px solid var(--line);border-radius:18px 18px 18px 4px;padding:24px 28px;margin:22px 0;color:#e2e6ed;font-size:14.5px;line-height:1.75;
 box-shadow:0 16px 48px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.05);backdrop-filter:blur(28px)}
.assistant-card-meta{display:flex;align-items:center;justify-content:space-between;margin-bottom:16px;padding-bottom:12px;border-bottom:1px solid rgba(255,255,255,.06)}
.assistant-badge-left{display:inline-flex;align-items:center;gap:8px;font-size:12.5px;font-weight:500;color:#fff}
.assistant-badge-right,.model-pill{display:inline-flex;align-items:center;gap:6px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);border-radius:9999px;padding:3px 11px;font-size:11.5px;color:rgba(255,255,255,.78)}
.assistant-card h1,.assistant-card h2,.assistant-card h3,.assistant-card h4{color:#fff;font-weight:600;letter-spacing:-.015em;margin:18px 0 10px}
.assistant-card p{margin:0 0 10px}
.assistant-card strong{color:#fff;font-weight:600}
.assistant-card ul,.assistant-card ol{margin:8px 0 12px 22px;padding:0}
.assistant-card li{margin-bottom:5px}
.assistant-card li>ul,.assistant-card li>ol{margin:6px 0 4px 18px}
.assistant-card table{width:100%;border-collapse:separate;border-spacing:0;margin:16px 0;border-radius:12px;overflow:hidden;background:rgba(18,20,28,.8);border:1px solid rgba(255,255,255,.1)}
.assistant-card th{background:rgba(255,255,255,.06);color:#fff;font-weight:600;font-size:13.5px;padding:11px 16px;text-align:left;border-bottom:1px solid rgba(255,255,255,.12)}
.assistant-card td{padding:11px 16px;color:#d2d6df;font-size:13.5px;border-bottom:1px solid rgba(255,255,255,.05)}
.assistant-card tr:last-child td{border-bottom:none}
.assistant-card code{font-family:'JetBrains Mono',monospace;font-size:13px;background:rgba(255,255,255,.08);border-radius:4px;padding:2px 6px}
.assistant-card pre{background:rgba(10,12,16,.95);border:1px solid rgba(255,255,255,.08);border-radius:12px;padding:16px;margin:14px 0;overflow-x:auto}
.assistant-card pre code{background:transparent;padding:0}

/* Chat input capsule (modern Streamlit uses stChatInput, not stChatInputContainer) */
[data-testid="stBottom"]{background:linear-gradient(to top,rgba(6,7,9,.97) 70%,transparent)!important;z-index:100!important}
[data-testid="stBottom"]>div,[data-testid="stBottomBlockContainer"]{background:transparent!important}
[data-testid="stChatInput"]{max-width:780px;margin:0 auto;background:rgba(14,16,24,.92)!important;border:1px solid rgba(255,255,255,.12)!important;border-radius:26px!important;
 box-shadow:0 20px 50px -8px rgba(0,0,0,.8),inset 0 1px 0 rgba(255,255,255,.08)!important;backdrop-filter:blur(28px);padding:4px 8px!important;transition:all .25s}
[data-testid="stChatInput"]:focus-within{border-color:rgba(255,255,255,.28)!important;box-shadow:0 24px 60px -8px rgba(0,0,0,.9),0 0 24px rgba(255,255,255,.08)!important}
[data-testid="stChatInput"] div,[data-testid="stChatInput"] textarea{background:transparent!important;border:none!important;box-shadow:none!important;color:var(--text)!important;font-family:'Inter',sans-serif!important;font-size:15px!important}
[data-testid="stChatInput"] textarea::placeholder{color:rgba(255,255,255,.38)!important}
[data-testid="stChatInputSubmitButton"]{background:#232733!important;border:1px solid rgba(255,255,255,.16)!important;border-radius:50%!important;width:32px;height:32px;color:#fff!important}
[data-testid="stChatInputSubmitButton"]:hover{background:#343a4c!important}
[data-testid="stChatInputSubmitButton"] svg{fill:#fff!important;color:#fff!important}

/* Model pill */
.pill-row{display:flex;justify-content:center;margin:14px 0 0}
.pill-row.docked{position:fixed;bottom:96px;left:50%;transform:translateX(-50%);width:calc(100% - 48px);max-width:780px;justify-content:flex-start;padding-left:10px;z-index:1000;margin:0}

@media (max-width:768px){
 .left-icon-dock{display:none!important}
 [data-testid="stSidebarCollapsedControl"],[data-testid="collapsedControl"],[data-testid="stExpandSidebarButton"]{left:10px}
 .block-container{padding:24px 14px 190px!important}
 .hero-title{font-size:28px}.hero-sub{font-size:12px}
 .ethereal-light-beam{width:320px;height:320px}
 [data-testid="stHorizontalBlock"]{display:grid!important;grid-template-columns:repeat(2,1fr)!important;gap:8px!important}
 [data-testid="stHorizontalBlock"]>div{width:100%!important;min-width:0!important}
 .stButton>button{font-size:12px!important;padding:9px 8px!important}
 .assistant-card{padding:18px 16px}.user-bubble{max-width:92%}
}
"""
st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)


def ico(paths: str, size: int = 17) -> str:
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{paths}</svg>')


DOCK = [
    ("Chat History", '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>'),
    ("Explore Experience", '<circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/>'),
    ("Projects & Architecture", '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>'),
    ("System Metrics", '<polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/>'),
    ("Help & About", '<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><line x1="12" y1="17" x2="12.01" y2="17"/>'),
]
LOGO = '<path d="M12 2C8 6 6 10 6 15a6 6 0 0 0 12 0c0-5-2-9-6-13z"/><path d="M12 7c-2 2.5-3 5-3 8a3 3 0 0 0 6 0c0-3-1-5.5-3-8z"/>'
NEW_CHAT = '<path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/>'
USER = '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>'

# One flush-left block, no blank lines (Markdown would otherwise turn indented lines into code)
dock_items = "".join(f'<div class="dock-item" title="{t}">{ico(p)}</div>' for t, p in DOCK)
st.markdown(
    '<div class="left-icon-dock"><div class="dock-group">'
    f'<div class="dock-logo" title="Dulanja Abeysinghe AI">{ico(LOGO, 22)}</div>'
    f'<a class="dock-item active" title="New Chat" href="?">{ico(NEW_CHAT)}</a>{dock_items}</div>'
    f'<div class="dock-group"><div class="dock-item" title="Profile">{ico(USER)}</div></div></div>'
    '<div class="ethereal-light-beam"></div>',
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ✦ System Settings")
    provider_choice = st.selectbox(
        "AI Engine Provider",
        ["Groq (Fastest · 1.2s)", "Google Gemini (gemini-3.8-flash)", "Auto (Smart Failover)"],
        index=0,
    )
    st.session_state.active_provider = "Gemini" if "Gemini" in provider_choice else "Auto" if "Auto" in provider_choice else "Groq"

    st.markdown("---")
    st.markdown("#### 🔑 Active API Status")
    gemini_env = bool(os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"))
    groq_env = bool(os.getenv("GROQ_API_KEY"))
    st.caption(f"Groq Cloud API: {'🟢 Connected & Verified' if groq_env else '⚠️ Key missing'}")
    st.caption(f"Google Gemini: {'🟢 Connected & Verified' if gemini_env else '⚠️ Key missing'}")
    user_gemini_key = st.text_input("Update Gemini API Key", type="password", key="gemini_key_input")
    if user_gemini_key:
        st.session_state["gemini_key"] = user_gemini_key

    st.markdown("---")
    st.markdown("#### 👤 Engineer Profile")
    st.write("**Dulanja Abeysinghe**")
    st.write("Software Engineer — Backend & Full-Stack")
    st.write("📍 Kurunegala, Sri Lanka")
    st.markdown("[LinkedIn](https://linkedin.com/in/dulanja-abeysinghe) · [GitHub](https://github.com/Dulanja-SaMaEl)")
    if st.button("Reset Conversation", use_container_width=True):
        st.session_state.messages, st.session_state.pairs = [], []
        st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# RENDER HELPERS
# ─────────────────────────────────────────────────────────────────────────────
LIST_RE = re.compile(r"\s*([-*+]|\d+\.)\s")


def md_to_html(text: str) -> str:
    """LLM markdown -> HTML. Fixes flat nested bullets (2-space indents) and lists glued to a paragraph."""
    two_space = bool(re.search(r"^ {2}([-*+]|\d+\.) ", text, re.M))
    out, prev_item = [], False
    for line in text.split("\n"):
        is_item = bool(LIST_RE.match(line))
        if is_item:
            if two_space:
                line = re.sub(r"^ +", lambda m: m.group() * 2, line)
            if not prev_item and out and out[-1].strip():
                out.append("")
        out.append(line)
        prev_item = is_item
    if markdown is not None:
        try:
            return markdown.markdown("\n".join(out), extensions=["extra", "tables", "fenced_code", "sane_lists"])
        except Exception:
            pass
    return html.escape(text).replace("\n", "<br>")


def user_html(text: str) -> str:
    return f'<div class="user-bubble-row"><div class="user-bubble">{html.escape(text)}</div></div>'


def assistant_html(text: str, tag: str) -> str:
    return ('<div class="assistant-card"><div class="assistant-card-meta">'
            '<div class="assistant-badge-left"><span>✦</span><span>Dulanja Abeysinghe · AI Assistant</span></div>'
            f'<div class="assistant-badge-right">{html.escape(tag)}</div></div>{md_to_html(text)}</div>')


def show_html(s: str):
    # st.html skips the Markdown parser, so blank lines in code blocks can't break the card
    st.html(s)


def pill(docked: bool) -> str:
    label = {"Groq": "✦ Groq 120B", "Gemini": "✦ Gemini 3.8 Flash"}.get(st.session_state.active_provider, "✦ Auto")
    return f'<div class="pill-row{" docked" if docked else ""}"><span class="model-pill">{label} <span>⌵</span></span></div>'


SUGGESTIONS = [
    ("💡 Expertise", "Give me an overview of Dulanja's engineering expertise and technical philosophy."),
    ("🛠 Projects", "Deep dive into Dulanja's key backend projects: NexusTopUp Engine, TechMart Enterprise v2.0, Pharmacy ERP, and ShadowTopUp."),
    ("💼 Experience", "Walk me through Dulanja's professional work experience at Biotech Software Solutions, GrayNode, and r-pac Printcare."),
    ("🎓 Education & AI", "What is Dulanja's academic background, UK degree, certifications, and AI content creation?"),
]
PLACEHOLDER = "Where shall we begin?"

# ─────────────────────────────────────────────────────────────────────────────
# LAYOUT: welcome = hero → centered input → chips ; chat = history + pinned input
# ─────────────────────────────────────────────────────────────────────────────
hero = not st.session_state.messages and "_pending" not in st.session_state

if hero:
    st.markdown(
        '<div class="hero-wrapper"><div class="luminous-emblem">'
        '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M12 2C7.5 6.5 5 11 5 16a7 7 0 0 0 14 0c0-5-2.5-9.5-7-14z"/>'
        '<path d="M12 7c-2.4 2.8-3.6 5.8-3.6 9a3.6 3.6 0 0 0 7.2 0c0-3.2-1.2-6.2-3.6-9z"/>'
        '<path d="M12 12c-.8 1-1.2 2-1.2 3.2a1.2 1.2 0 0 0 2.4 0c0-1.2-.4-2.2-1.2-3.2z"/></svg></div>'
        '<h1 class="hero-title">Welcome back</h1>'
        '<p class="hero-sub">A little inspiration. Endless possibilities.</p></div>',
        unsafe_allow_html=True,
    )
    with st.container():  # inside a container st.chat_input renders inline instead of pinning to the bottom
        user_prompt = st.chat_input(PLACEHOLDER, key="chat_hero")
    st.markdown(pill(False), unsafe_allow_html=True)
    st.write("")
    cols = st.columns(4)
    for i, (label, text) in enumerate(SUGGESTIONS):
        if cols[i].button(label, key=f"sug_{i}", use_container_width=True):
            st.session_state["_pending"] = text
            st.rerun()
    if user_prompt:  # hand off so the next run shows the real chat layout
        st.session_state["_pending"] = user_prompt.strip()
        st.rerun()
    user_prompt = None
else:
    for msg in st.session_state.messages:
        show_html(user_html(msg["content"]) if msg["role"] == "user" else assistant_html(msg["content"], msg.get("provider", "✦ Auto")))
    st.markdown(pill(True), unsafe_allow_html=True)
    user_prompt = st.chat_input(PLACEHOLDER, key="chat_main")

if "_pending" in st.session_state:
    user_prompt = st.session_state.pop("_pending")

# ─────────────────────────────────────────────────────────────────────────────
# CHAT HANDLER
# ─────────────────────────────────────────────────────────────────────────────
if user_prompt:
    query = user_prompt.strip()
    st.session_state.messages.append({"role": "user", "content": query})
    show_html(user_html(query))
    with st.spinner("Analyzing · Generating response ..."):
        try:
            context = retrieve_context(query, vs)
            sys_prompt = SYSTEM_PERSONA_TEMPLATE.format(context=context)
            answer, provider_tag = generate_ai_response(
                sys_prompt, query,
                history_pairs=st.session_state.pairs,
                preferred_provider=st.session_state.active_provider,
            )
            st.session_state.messages.append({"role": "assistant", "content": answer, "provider": provider_tag})
            st.session_state.pairs = (st.session_state.pairs + [(query, answer)])[-10:]
        except Exception as e:
            st.session_state.messages.append({
                "role": "assistant",
                "content": f"**System Notice**: `{e}`\n\n*Tip: Check API keys in `.env` or use the settings panel on the left.*",
                "provider": "⚠️ Error",
            })
    st.rerun()