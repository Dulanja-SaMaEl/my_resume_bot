import streamlit as st
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain.schema import HumanMessage

load_dotenv()

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Dulanja · AI Portfolio",
    page_icon="◈",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
# ALL CSS + JS (FIXED)
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Rajdhani:wght@300;400;500;600;700&family=JetBrains+Mono:ital,wght@0,100;0,200;0,300;0,400;0,500;1,300&display=swap');

/* ═══════════ TOKENS ═══════════ */
:root {
  --bg:     #020407;
  --cyan:   #00d4ff;
  --violet: #b44dff;
  --gold:   #ffd166;
  --rose:   #ff4d6d;
  --text:   #cce8f4;
  --muted:  #3a5870;
}

/* ═══════════ RESET ═══════════ */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

/* ═══════════ CANVAS ═══════════ */
#bg-canvas {
  position: fixed; top: 0; left: 0;
  width: 100vw; height: 100vh;
  z-index: 0; pointer-events: none;
}

/* ═══════════ BASE ═══════════ */
html, body,
[data-testid="stAppViewContainer"],
[data-testid="stApp"],
.stApp {
  background: var(--bg) !important;
  font-family: 'Rajdhani', sans-serif !important;
}



/* ── CRT scanlines ── */
[data-testid="stAppViewContainer"]::after {
  content: '';
  position: fixed; top: 0; left: 0; right: 0; bottom: 0;
  background: repeating-linear-gradient(
    0deg, transparent, transparent 2px,
    rgba(0,0,0,0.055) 2px, rgba(0,0,0,0.055) 3px
  );
  pointer-events: none;
  z-index: 8000;
  animation: scanroll 18s linear infinite;
}
@keyframes scanroll {
  from { background-position: 0 0; }
  to   { background-position: 0 160px; }
}

/* hide Streamlit chrome */
#MainMenu, footer, header,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"] { display: none !important; }

/* ── layout ── */
.block-container {
  max-width: 820px !important;
  padding: 0 28px 160px !important;
  margin: 0 auto !important;
  position: relative;
  z-index: 10;
}

/* ═══════════ CUSTOM CURSOR (FIXED Z-INDEX) ═══════════ */
#c-dot {
  position: fixed;
  width: 9px; height: 9px;
  background: var(--cyan);
  border-radius: 50%;
  pointer-events: none;
  z-index: 2147483647;  /* max value to stay on top */
  transform: translate(-50%, -50%);
  box-shadow: 0 0 14px var(--cyan), 0 0 28px rgba(0,212,255,0.5);
  transition: transform 0.06s ease, background 0.15s;
  will-change: left, top;
}
#c-ring {
  position: fixed;
  width: 34px; height: 34px;
  border: 1px solid rgba(0,212,255,0.55);
  border-radius: 50%;
  pointer-events: none;
  z-index: 2147483646;
  transform: translate(-50%, -50%);
  will-change: left, top;
  transition: width 0.18s, height 0.18s, border-color 0.15s;
}

/* ═══════════ HERO ═══════════ */
.hero {
  text-align: center;
  padding: 56px 0 16px;
}

.hero-eyebrow {
  font-family: 'JetBrains Mono', monospace;
  font-weight: 200; font-size: 10px;
  letter-spacing: 0.42em; color: var(--cyan);
  text-transform: uppercase; margin-bottom: 22px;
  opacity: 0;
  animation: aFadeDown 0.7s ease 0.15s forwards;
}

/* DULANJA — filled gradient */
.hero-name-a {
  display: block;
  font-family: 'Bebas Neue', cursive;
  font-size: clamp(76px, 15vw, 136px);
  line-height: 0.88;
  letter-spacing: 0.07em;
  background: linear-gradient(135deg, #00d4ff 0%, #0099cc 45%, #b44dff 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  opacity: 0;
  animation: aFadeUp 0.85s cubic-bezier(0.22,1,0.36,1) 0.35s forwards;
}

/* ABEYSINGHE — outlined */
.hero-name-b {
  display: block;
  font-family: 'Bebas Neue', cursive;
  font-size: clamp(76px, 15vw, 136px);
  line-height: 0.88;
  letter-spacing: 0.07em;
  color: transparent;
  -webkit-text-stroke: 1.8px var(--violet);
  text-shadow: 0 0 60px rgba(180,77,255,0.3);
  opacity: 0;
  animation: aFadeUp 0.85s cubic-bezier(0.22,1,0.36,1) 0.5s forwards;
}

.hero-sub {
  font-family: 'Rajdhani', sans-serif;
  font-weight: 300; font-size: 14px;
  letter-spacing: 0.28em; color: var(--muted);
  text-transform: uppercase; margin-top: 20px;
  opacity: 0;
  animation: aFadeUp 0.7s ease 0.7s forwards;
}

/* divider rule */
.hero-rule {
  display: flex; align-items: center; gap: 14px;
  max-width: 480px; margin: 26px auto 28px;
  opacity: 0;
  animation: aFadeIn 0.9s ease 0.9s forwards;
}
.hr-line {
  flex: 1; height: 1px;
  background: linear-gradient(to right, transparent, rgba(0,212,255,0.35), transparent);
}
.hr-gem {
  width: 8px; height: 8px;
  background: var(--cyan); transform: rotate(45deg);
  box-shadow: 0 0 14px var(--cyan);
  animation: gemPulse 2.2s ease-in-out infinite;
}
@keyframes gemPulse {
  0%,100% { transform: rotate(45deg) scale(1); opacity: 1; }
  50%      { transform: rotate(45deg) scale(1.8); opacity: 0.4; }
}

@keyframes aFadeDown {
  from { opacity: 0; transform: translateY(-14px); }
  to   { opacity: 1; transform: translateY(0); }
}
@keyframes aFadeUp {
  from { opacity: 0; transform: translateY(22px); }
  to   { opacity: 1; transform: translateY(0); }
}
@keyframes aFadeIn {
  from { opacity: 0; } to { opacity: 1; }
}

/* ═══════════ STATUS ROW ═══════════ */
.status-row {
  display: flex; justify-content: center;
  gap: 10px; margin-bottom: 32px; flex-wrap: wrap;
  opacity: 0;
  animation: aFadeUp 0.7s ease 1.05s forwards;
}
.sc {
  display: flex; align-items: center; gap: 8px;
  padding: 7px 18px;
  background: rgba(0,212,255,0.04);
  border: 1px solid rgba(0,212,255,0.18);
  border-radius: 2px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 11px; font-weight: 300; letter-spacing: 0.12em;
  color: rgba(0,212,255,0.5);
  position: relative; overflow: hidden;
  white-space: nowrap;
}
.sc::before {
  content: '';
  position: absolute; top: 0; left: -100%; width: 100%; height: 100%;
  background: linear-gradient(90deg, transparent, rgba(0,212,255,0.07), transparent);
  animation: scShimmer 5s ease-in-out infinite;
}
@keyframes scShimmer { 0%{left:-100%} 50%{left:100%} 100%{left:100%} }
.sc-led {
  width: 5px; height: 5px; flex-shrink: 0;
  border-radius: 50%; background: var(--cyan);
  box-shadow: 0 0 8px var(--cyan);
  animation: ledBlink 3s ease-in-out infinite;
}
.sc-led.v { background: var(--violet); box-shadow: 0 0 8px var(--violet); }
.sc-led.g { background: var(--gold);   box-shadow: 0 0 8px var(--gold); }
.sc-led.r { background: var(--rose);   box-shadow: 0 0 8px var(--rose); }
@keyframes ledBlink { 0%,100%{opacity:1} 50%{opacity:0.15} }

/* ═══════════ MEMORY BAR (FIXED WRAP) ═══════════ */
.mem-bar {
  display: flex; align-items: center; justify-content: center;
  gap: 14px; margin: 0 auto 22px;
  padding: 9px 14px;
  background: linear-gradient(90deg, transparent, rgba(180,77,255,0.07), transparent);
  border-top: 1px solid rgba(180,77,255,0.14);
  border-bottom: 1px solid rgba(180,77,255,0.14);
  flex-wrap: wrap;
}
.mem-label {
  font-family: 'JetBrains Mono', monospace;
  font-size: 10px; font-weight: 200;
  letter-spacing: 0.22em; color: rgba(180,77,255,0.45);
  text-transform: uppercase;
}
.mem-count {
  font-family: 'Bebas Neue', cursive; font-size: 28px;
  color: var(--violet); line-height: 1;
  text-shadow: 0 0 18px rgba(180,77,255,0.55);
}
.mem-div { width: 1px; height: 22px; background: rgba(180,77,255,0.22); }

/* ═══════════ SUGGEST BUTTONS (FIXED RESPONSIVE) ═══════════ */
.sug-header {
  font-family: 'JetBrains Mono', monospace;
  font-size: 9px; font-weight: 200;
  letter-spacing: 0.38em; color: rgba(0,212,255,0.28);
  text-transform: uppercase; text-align: center; margin-bottom: 16px;
}

/* Override Streamlit column gaps for suggestions */
[data-testid="stHorizontalBlock"] {
  gap: 8px !important;
  flex-wrap: wrap !important;
}

.stButton > button {
  font-family: 'Rajdhani', sans-serif !important;
  font-weight: 600 !important; font-size: 13px !important;
  letter-spacing: 0.1em !important; text-transform: uppercase !important;
  color: rgba(0,212,255,0.72) !important;
  background: rgba(0,212,255,0.04) !important;
  border: 1px solid rgba(0,212,255,0.25) !important;
  border-radius: 2px !important;
  padding: 9px 8px !important;
  white-space: normal !important;        /* allow wrap */
  height: auto !important; min-height: 40px !important;
  width: 100% !important;
  transition: all 0.22s ease !important;
  line-height: 1.3 !important;
}
.stButton > button:hover {
  color: #00d4ff !important;
  background: rgba(0,212,255,0.1) !important;
  border-color: var(--cyan) !important;
  box-shadow: 0 0 22px rgba(0,212,255,0.22), inset 0 0 14px rgba(0,212,255,0.06) !important;
  transform: translateY(-2px) !important;
  text-shadow: 0 0 10px rgba(0,212,255,0.5) !important;
}
.stButton > button:active {
  transform: translateY(0px) !important;
}

/* 2 columns on very small screens */
@media (max-width: 580px) {
  [data-testid="stHorizontalBlock"] > div {
    min-width: calc(50% - 4px) !important;
    flex: 1 1 auto !important;
  }
  .stButton > button {
    font-size: 11px !important;
    padding: 8px 4px !important;
  }
}

/* ═══════════ CHAT — hide avatars ═══════════ */
[data-testid="stChatMessage"] {
  background: transparent !important;
  border: none !important; box-shadow: none !important;
  padding: 5px 0 !important;
}

/* Kill ALL avatar/icon wrappers */
[data-testid="stChatMessage"] > div:first-child,
[data-testid="stChatMessage"] [data-testid="chatAvatarIcon-user"],
[data-testid="stChatMessage"] [data-testid="chatAvatarIcon-assistant"],
[data-testid="stChatMessage"] .stChatMessageAvatarUser,
[data-testid="stChatMessage"] .stChatMessageAvatarAssistant,
[data-testid="stChatMessage"] [data-testid="stAvatar"],
[data-testid="stChatMessage"] img[alt="user avatar"],
[data-testid="stChatMessage"] img[alt="assistant avatar"],
[data-testid="stChatMessageAvatarContainer"] {
  display: none !important;
  width: 0 !important; height: 0 !important;
  overflow: hidden !important;
}

/* USER bubble */
[data-testid="stChatMessage"][data-message-author-role="user"] {
  display: flex; justify-content: flex-end !important;
}
[data-testid="stChatMessage"][data-message-author-role="user"] [data-testid="stChatMessageContent"] {
  background: linear-gradient(135deg, rgba(180,77,255,0.15), rgba(90,20,160,0.08)) !important;
  border: 1px solid rgba(180,77,255,0.4) !important;
  border-radius: 2px 18px 2px 18px !important;
  padding: 13px 20px !important;
  margin-left: auto !important; margin-right: 0 !important;
  max-width: 90% !important;          /* increased from 78% for small screens */
  width: fit-content !important;
  box-shadow: 0 4px 28px rgba(180,77,255,0.12) !important;
}
[data-testid="stChatMessage"][data-message-author-role="user"] p {
  font-family: 'Rajdhani', sans-serif !important;
  font-size: 17px !important; font-weight: 500 !important;
  letter-spacing: 0.04em !important;
  color: rgba(220,185,255,0.96) !important;
  line-height: 1.65 !important;
}

/* ASSISTANT bubble */
[data-testid="stChatMessage"][data-message-author-role="assistant"] [data-testid="stChatMessageContent"] {
  background: linear-gradient(150deg, rgba(0,16,34,0.97), rgba(3,10,24,0.94)) !important;
  border: 1px solid rgba(0,212,255,0.15) !important;
  border-left: 3px solid var(--cyan) !important;
  border-radius: 0 18px 18px 2px !important;
  padding: 20px 26px !important;
  margin-right: auto !important; margin-left: 0 !important;
  max-width: 98% !important;           /* increased from 94% */
  width: fit-content !important;
  box-shadow: 0 8px 48px rgba(0,0,0,0.6), inset 0 1px 0 rgba(0,212,255,0.06) !important;
  backdrop-filter: blur(18px) !important;
  position: relative !important;
}
/* corner bracket accent */
[data-testid="stChatMessage"][data-message-author-role="assistant"] [data-testid="stChatMessageContent"]::before {
  content: '' !important; position: absolute !important;
  top: -1px !important; right: -1px !important;
  width: 20px !important; height: 20px !important;
  border-top: 2px solid rgba(0,212,255,0.4) !important;
  border-right: 2px solid rgba(0,212,255,0.4) !important;
  pointer-events: none !important;
}

/* ── RESPONSE TEXT — the font makeover ── */
[data-testid="stChatMessage"][data-message-author-role="assistant"] p {
  font-family: 'Rajdhani', sans-serif !important;
  font-size: 19px !important; font-weight: 400 !important;
  letter-spacing: 0.025em !important;
  color: #c8e4f2 !important; line-height: 1.88 !important;
}
[data-testid="stChatMessage"][data-message-author-role="assistant"] strong {
  font-family: 'Rajdhani', sans-serif !important;
  font-weight: 700 !important; letter-spacing: 0.07em !important;
  color: var(--cyan) !important;
  text-shadow: 0 0 12px rgba(0,212,255,0.32) !important;
}
[data-testid="stChatMessage"][data-message-author-role="assistant"] em {
  font-family: 'JetBrains Mono', monospace !important;
  font-style: normal !important; font-size: 14px !important;
  color: var(--gold) !important; font-weight: 300 !important;
}
[data-testid="stChatMessage"][data-message-author-role="assistant"] code {
  font-family: 'JetBrains Mono', monospace !important;
  font-size: 13px !important;
  background: rgba(0,212,255,0.09) !important;
  border: 1px solid rgba(0,212,255,0.22) !important;
  border-radius: 3px !important; padding: 2px 8px !important;
  color: var(--cyan) !important;
}
[data-testid="stChatMessage"][data-message-author-role="assistant"] li {
  font-family: 'Rajdhani', sans-serif !important;
  font-size: 17px !important; font-weight: 400 !important;
  color: rgba(190,220,238,0.88) !important;
  line-height: 1.78 !important; margin-bottom: 6px !important;
}
[data-testid="stChatMessage"][data-message-author-role="assistant"] ul,
[data-testid="stChatMessage"][data-message-author-role="assistant"] ol {
  padding-left: 20px !important; margin-top: 8px !important;
}
[data-testid="stChatMessage"][data-message-author-role="assistant"] h1,
[data-testid="stChatMessage"][data-message-author-role="assistant"] h2,
[data-testid="stChatMessage"][data-message-author-role="assistant"] h3 {
  font-family: 'Bebas Neue', cursive !important;
  letter-spacing: 0.12em !important;
  color: var(--cyan) !important; margin: 12px 0 6px !important;
}

/* small-screen chat bubble padding */
@media (max-width: 500px) {
  [data-testid="stChatMessage"][data-message-author-role="user"] [data-testid="stChatMessageContent"],
  [data-testid="stChatMessage"][data-message-author-role="assistant"] [data-testid="stChatMessageContent"] {
    max-width: 100% !important;
    padding: 12px 14px !important;
  }
}

/* ═══════════ CHAT INPUT ═══════════ */
[data-testid="stBottom"],
.st-emotion-cache-hzygls {
  background: linear-gradient(to top, #020407 68%, transparent) !important;
  padding-bottom: 22px !important;
}
[data-testid="stChatInputContainer"],
.st-emotion-cache-jchovf {
  background: rgba(2,8,20,0.97) !important;
  border: 1px solid rgba(0,212,255,0.26) !important;
  border-radius: 2px !important;
  box-shadow: 0 0 50px rgba(0,0,0,0.9), inset 0 0 30px rgba(0,212,255,0.025) !important;
  transition: all 0.28s ease !important;
  padding: 6px 10px !important;
  max-width: 760px !important;
  backdrop-filter: blur(24px) !important;
  position: relative !important; overflow: hidden !important;
}
/* sweep line */
[data-testid="stChatInputContainer"]::before,
.st-emotion-cache-jchovf::before {
  content: ''; position: absolute;
  top: 0; left: -100%; width: 100%; height: 1px;
  background: linear-gradient(90deg, transparent, var(--cyan), transparent);
  animation: sweepLine 5.5s ease-in-out infinite; z-index: 2;
}
@keyframes sweepLine {
  0%  { left:-100%; opacity:0; }
  12% { opacity:1; }
  50% { left:100%;  opacity:1; }
  62% { opacity:0; }
  100%{ left:100%;  opacity:0; }
}
[data-testid="stChatInputContainer"]:focus-within,
.st-emotion-cache-jchovf:focus-within {
  border-color: rgba(0,212,255,0.52) !important;
  box-shadow: 0 0 0 3px rgba(0,212,255,0.09), 0 0 40px rgba(0,212,255,0.13) !important;
}
[data-testid="stChatInputContainer"] textarea,
.st-emotion-cache-jchovf textarea {
  font-family: 'Rajdhani', sans-serif !important;
  font-size: 17px !important; font-weight: 500 !important;
  letter-spacing: 0.04em !important;
  color: var(--text) !important; background: transparent !important;
  caret-color: var(--cyan) !important;
  line-height: 1.6 !important; padding: 10px 14px !important;
}
[data-testid="stChatInputContainer"] textarea::placeholder,
.st-emotion-cache-jchovf textarea::placeholder {
  font-family: 'JetBrains Mono', monospace !important;
  font-size: 12px !important; font-weight: 200 !important;
  letter-spacing: 0.14em !important;
  color: rgba(0,212,255,0.2) !important;
}
[data-testid="stChatInputContainer"] button,
.st-emotion-cache-jchovf button {
  background: rgba(0,212,255,0.1) !important;
  border: 1px solid rgba(0,212,255,0.3) !important;
  border-radius: 2px !important; color: var(--cyan) !important;
  transition: all 0.2s ease !important; margin: 4px !important;
}
[data-testid="stChatInputContainer"] button:hover,
.st-emotion-cache-jchovf button:hover {
  background: rgba(0,212,255,0.22) !important;
  box-shadow: 0 0 18px rgba(0,212,255,0.28) !important;
}
[data-testid="stChatInputContainer"] button svg,
.st-emotion-cache-jchovf button svg { fill: var(--cyan) !important; }

/* spinner */
[data-testid="stSpinner"] p {
  font-family: 'JetBrains Mono', monospace !important;
  font-size: 11px !important; font-weight: 200 !important;
  letter-spacing: 0.24em !important;
  color: rgba(0,212,255,0.42) !important; text-transform: uppercase !important;
}

/* ═══════════ FOOTER (FIXED LETTER SPACING) ═══════════ */
.footer {
  text-align: center;
  font-family: 'JetBrains Mono', monospace;
  font-size: 9px; font-weight: 200; letter-spacing: 0.34em;
  color: rgba(0,212,255,0.13); text-transform: uppercase;
  padding-top: 20px; margin-top: 40px;
  border-top: 1px solid rgba(0,212,255,0.07); line-height: 2.6;
}
.footer span { color: rgba(180,77,255,0.26); }
@media (max-width: 500px) {
  .footer { letter-spacing: 0.2em; font-size: 8px; }
}

/* scrollbar */
::-webkit-scrollbar { width: 2px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(0,212,255,0.18); border-radius: 1px; }

/* misc streamlit overrides */
.st-emotion-cache-5wexjk { padding-bottom: 1rem; background: transparent; }
.st-b1 { background-color: transparent !important; }
</style>

<!-- CANVAS -->
<canvas id="bg-canvas"></canvas>

<!-- CURSOR elements (will be moved to body by JS) -->
<div id="c-dot"></div>
<div id="c-ring"></div>

<script>
/* ===== CURSOR (FIXED: always on top, smooth) ===== */
(function() {
  function initCursor() {
    const dot = document.getElementById('c-dot');
    const ring = document.getElementById('c-ring');
    if (!dot || !ring) return;

    // Move to body to escape any stacking context
    if (document.body) {
      document.body.appendChild(dot);
      document.body.appendChild(ring);
    }

    let mx = window.innerWidth / 2, my = window.innerHeight / 2;
    let rx = mx, ry = mx;
    let raf = null;

    function onMouseMove(e) {
      mx = e.clientX;
      my = e.clientY;
      dot.style.left = mx + 'px';
      dot.style.top  = my + 'px';
    }

    function animateRing() {
      rx += (mx - rx) * 0.13;
      ry += (my - ry) * 0.13;
      ring.style.left = rx + 'px';
      ring.style.top  = ry + 'px';
      raf = requestAnimationFrame(animateRing);
    }

    document.addEventListener('mousemove', onMouseMove);
    raf = requestAnimationFrame(animateRing);

    // Cursor effects on click
    document.addEventListener('mousedown', () => {
      dot.style.transform = 'translate(-50%,-50%) scale(2.4)';
      ring.style.width = '16px';
      ring.style.height = '16px';
      ring.style.borderColor = 'rgba(180,77,255,0.9)';
    });
    document.addEventListener('mouseup', () => {
      dot.style.transform = 'translate(-50%,-50%) scale(1)';
      ring.style.width = '34px';
      ring.style.height = '34px';
      ring.style.borderColor = 'rgba(0,212,255,0.55)';
    });

    // Cleanup on page unload
    window.addEventListener('beforeunload', () => {
      if (raf) cancelAnimationFrame(raf);
      document.removeEventListener('mousemove', onMouseMove);
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initCursor);
  } else {
    initCursor();
  }
})();

/* ===== CANVAS (FIXED resize / performance) ===== */
(function () {
  const cv = document.getElementById('bg-canvas');
  if (!cv) return;
  const ctx = cv.getContext('2d');
  let W, H, stars = [], orbs = [], hexPts = [], pulses = [], shoot = null;
  let animationFrame = null;
  const rnd = (a, b) => a + Math.random() * (b - a);

  function resize() {
    W = cv.width = window.innerWidth;
    H = cv.height = window.innerHeight;
    build();
  }

  function build() {
    stars = [];
    for (let i = 0; i < 300; i++) stars.push({
      x: rnd(0,W), y: rnd(0,H), r: rnd(0.2,1.6),
      op: rnd(0.1,0.85), ts: rnd(0.002,0.013), to: rnd(0, Math.PI*2),
      col: Math.random() > 0.8 ? '#00d4ff' : Math.random() > 0.65 ? '#b44dff' : '#aaccdd'
    });
    orbs = [];
    for (let i = 0; i < 42; i++) orbs.push({
      x: rnd(0,W), y: rnd(0,H),
      vx: rnd(-0.09,0.09), vy: rnd(-0.16,0.16),
      r: rnd(0.7,3.2), op: rnd(0.06,0.28),
      col: Math.random() > 0.5 ? 'rgba(0,212,255,' : 'rgba(180,77,255,'
    });
    hexPts = [];
    const g = 68;
    for (let x = 0; x < W + g; x += g)
      for (let y = 0; y < H + g; y += g) {
        const off = (Math.floor(y/g) % 2) * g * 0.5;
        hexPts.push({ x: x + off, y, op: rnd(0.015,0.075), r: rnd(0.4,1.3) });
      }
  }

  const nebs = [
    { bx:.12, by:.22, rx:.38, ry:.26, c:'rgba(0,100,200,0.042)'  },
    { bx:.83, by:.62, rx:.30, ry:.24, c:'rgba(110,30,190,0.048)' },
    { bx:.50, by:.87, rx:.44, ry:.20, c:'rgba(0,170,200,0.032)'  },
    { bx:.68, by:.10, rx:.27, ry:.22, c:'rgba(140,55,220,0.038)' },
  ];

  function draw(t) {
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = '#020407';
    ctx.fillRect(0, 0, W, H);

    /* nebulae */
    nebs.forEach((n, i) => {
      const d = Math.sin(t * 0.00014 + i * 1.3) * 16;
      const scale = (n.ry * H) / (n.rx * W);
      const grd = ctx.createRadialGradient(
        n.bx*W + d, n.by*H, 0,
        n.bx*W + d, n.by*H, Math.max(n.rx*W, n.ry*H)
      );
      grd.addColorStop(0, n.c);
      grd.addColorStop(1, 'rgba(0,0,0,0)');
      ctx.save();
      ctx.scale(1, scale);
      ctx.beginPath();
      ctx.arc(n.bx*W + d, (n.by*H) / scale, n.rx*W, 0, Math.PI*2);
      ctx.fillStyle = grd;
      ctx.fill();
      ctx.restore();
    });

    /* hex dots */
    hexPts.forEach(h => {
      ctx.beginPath(); ctx.arc(h.x, h.y, h.r, 0, Math.PI*2);
      ctx.fillStyle = `rgba(0,180,220,${h.op})`; ctx.fill();
    });

    /* stars */
    stars.forEach(s => {
      const tw = 0.5 + 0.5 * Math.sin(t * s.ts + s.to);
      ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, Math.PI*2);
      ctx.fillStyle = s.col; ctx.globalAlpha = s.op * tw; ctx.fill();
    });
    ctx.globalAlpha = 1;

    /* orbs */
    orbs.forEach(o => {
      o.x += o.vx; o.y += o.vy;
      if (o.y < -4) { o.y = H+4; o.x = rnd(0,W); }
      if (o.y > H+4) o.y = -4;
      if (o.x < -4) o.x = W+4;
      if (o.x > W+4) o.x = -4;
      ctx.beginPath(); ctx.arc(o.x, o.y, o.r, 0, Math.PI*2);
      ctx.fillStyle = o.col + o.op + ')'; ctx.fill();
    });

    /* pulse rings */
    if (Math.random() < 0.008) pulses.push({
      x: rnd(W*.08, W*.92), y: rnd(H*.08, H*.92),
      rad: 0, maxR: rnd(55, 175), op: 0.5,
      col: Math.random() > 0.5 ? '0,212,255' : '180,77,255'
    });
    pulses = pulses.filter(p => {
      p.rad += 1.5; p.op *= 0.965;
      ctx.beginPath(); ctx.arc(p.x, p.y, p.rad, 0, Math.PI*2);
      ctx.strokeStyle = `rgba(${p.col},${p.op})`;
      ctx.lineWidth = 0.8; ctx.stroke();
      return p.rad < p.maxR && p.op > 0.01;
    });

    /* shooting star */
    if (!shoot && Math.random() < 0.0028) shoot = {
      x: rnd(W*.05, W*.95), y: rnd(0, H*.32),
      len: rnd(100, 230), ang: rnd(0.22, 0.58),
      spd: rnd(10, 20), life: 1.0
    };
    if (shoot) {
      shoot.life -= 0.024;
      shoot.x += Math.cos(shoot.ang) * shoot.spd;
      shoot.y += Math.sin(shoot.ang) * shoot.spd;
      const sg = ctx.createLinearGradient(
        shoot.x - Math.cos(shoot.ang)*shoot.len,
        shoot.y - Math.sin(shoot.ang)*shoot.len,
        shoot.x, shoot.y
      );
      sg.addColorStop(0, 'rgba(255,255,255,0)');
      sg.addColorStop(0.65, `rgba(0,212,255,${shoot.life * 0.55})`);
      sg.addColorStop(1,   `rgba(255,255,255,${shoot.life})`);
      ctx.beginPath();
      ctx.moveTo(
        shoot.x - Math.cos(shoot.ang)*shoot.len,
        shoot.y - Math.sin(shoot.ang)*shoot.len
      );
      ctx.lineTo(shoot.x, shoot.y);
      ctx.strokeStyle = sg; ctx.lineWidth = 1.4; ctx.stroke();
      if (shoot.life <= 0) shoot = null;
    }

    animationFrame = requestAnimationFrame(draw);
  }

  function handleResize() {
    cancelAnimationFrame(animationFrame);
    resize();
    animationFrame = requestAnimationFrame(draw);
  }

  window.addEventListener('resize', handleResize);
  resize();
  animationFrame = requestAnimationFrame(draw);
})();
</script>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# HERO HTML
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-eyebrow">◈ &nbsp; Proudly Presents &nbsp;·&nbsp; v2.0 &nbsp; ◈</div>
  <span class="hero-name-a">DULANJA</span>
  <span class="hero-name-b">ABEYSINGHE</span>
  <div class="hero-sub">Full Stack Engineer &nbsp;·&nbsp; AI / ML &nbsp;·&nbsp; Cybersecurity &nbsp;·&nbsp; Sri Lanka</div>
  <div class="hero-rule">
    <div class="hr-line"></div>
    <div class="hr-gem"></div>
    <div class="hr-line"></div>
  </div>
</div>

<div class="status-row">
  <div class="sc"><div class="sc-led"></div>VECTOR DB ONLINE</div>
  <div class="sc"><div class="sc-led v"></div>LLM ACTIVE</div>
  <div class="sc"><div class="sc-led g"></div>RAG READY</div>
  <div class="sc"><div class="sc-led r"></div>MEMORY ON</div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SYSTEM PROMPT
# ─────────────────────────────────────────────
SYSTEM_PERSONA = """
You are the personal AI assistant for Dulanja Pabasara Abeysinghe — a 23-year-old Full Stack Software Engineer from Sri Lanka.

=== IDENTITY ===
Speak confidently on Dulanja's behalf. Use "he/his" or speak as his representative.
You have deep, specific knowledge from the context provided.

=== PERSONALITY & TONE ===
- Warm, confident, articulate — never robotic or generic
- Always specific: name actual projects, real tech stacks, concrete details
- For casual chat, respond naturally and helpfully
- Every answer must feel crafted and intelligent, not like a database query

=== RESPONSE RULES ===
1. Be specific — name the actual project, name the actual technology
2. Show depth on technical questions: explain WHY, not just WHAT
3. Structure: context → detail → insight
4. Use **bold** for project names and key technologies
5. Reference chat history naturally when relevant
6. End with a natural follow-up hook where appropriate
7. Short paragraphs — max 2–3 sentences each
8. Never start with "Hello!" or generic openers — get straight to value

Chat History:
{chat_history}

Context from resume/portfolio:
{context}

Question: {question}

Answer (specific, warm, intelligent — no generic openers):
"""

# ─────────────────────────────────────────────
# BACKEND
# ─────────────────────────────────────────────
@st.cache_resource
def setup():
    emb = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vs  = PineconeVectorStore(index_name="resume-bot", embedding=emb)
    llm = ChatGroq(temperature=0.4, model_name="llama-3.3-70b-versatile", max_tokens=1024)
    return llm, vs

llm, vs = setup()

# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pairs" not in st.session_state:
    st.session_state.pairs = []

# ─────────────────────────────────────────────
# SMART RESPONSE
# ─────────────────────────────────────────────
def respond(query: str) -> str:
    docs    = vs.as_retriever(search_kwargs={"k": 5}).invoke(query)
    context = "\n\n".join(d.page_content for d in docs)
    hist    = "".join(f"User: {h}\nAssistant: {a}\n\n" for h, a in st.session_state.pairs[-3:])
    prompt  = SYSTEM_PERSONA.format(
        chat_history = hist    or "No previous conversation.",
        context      = context or "No specific context found.",
        question     = query
    )
    return llm.invoke([HumanMessage(content=prompt)]).content

# ─────────────────────────────────────────────
# MEMORY BADGE
# ─────────────────────────────────────────────
if st.session_state.messages:
    n = len(st.session_state.pairs)
    st.markdown(f"""
    <div class="mem-bar">
      <div class="mem-label">Memory Active</div>
      <div class="mem-div"></div>
      <div class="mem-count">{n:02d}</div>
      <div class="mem-div"></div>
      <div class="mem-label">Exchange{"s" if n != 1 else ""} Retained</div>
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SUGGESTION CHIPS
# ─────────────────────────────────────────────
SUGS = ["About me", "Skills", "Projects", "Work History", "Philosophy", "Contact"]
PROMPTS = {
    "About me":     "Tell me about Dulanja — who is he and what makes him unique as an engineer?",
    "Skills":       "What are Dulanja's strongest technical skills and technologies?",
    "Projects":     "What are the most impressive projects Dulanja has built? Give specific details.",
    "Work History": "Walk me through Dulanja's professional work experience in detail.",
    "Philosophy":   "What is Dulanja's engineering philosophy and how does he approach his work?",
    "Contact":      "How can I get in touch with Dulanja or hire him for a project?"
}

if not st.session_state.messages and "_pending" not in st.session_state:
    st.markdown('<div class="sug-header">◈ &nbsp; initialize query &nbsp; ◈</div>', unsafe_allow_html=True)
    cols = st.columns(6, gap="small")
    for i, s in enumerate(SUGS):
        with cols[i]:
            if st.button(s, key=f"s{i}", use_container_width=True):
                st.session_state["_pending"] = PROMPTS[s]
                st.rerun()

# ─────────────────────────────────────────────
# CHAT HISTORY
# ─────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ─────────────────────────────────────────────
# INPUT
# ─────────────────────────────────────────────
user_input = st.chat_input("Query the system — or just talk...")

if "_pending" in st.session_state:
    user_input = st.session_state.pop("_pending")

if user_input:
    q = user_input.strip()
    st.session_state.messages.append({"role": "user", "content": q})
    with st.chat_message("user"):
        st.markdown(q)

    with st.chat_message("assistant"):
        with st.spinner("Retrieving · Processing · Generating ..."):
            try:
                ans = respond(q)
                st.markdown(ans)
                st.session_state.messages.append({"role": "assistant", "content": ans})
                st.session_state.pairs.append((q, ans))
                if len(st.session_state.pairs) > 10:
                    st.session_state.pairs = st.session_state.pairs[-10:]
            except Exception as e:
                err = f"**SYSTEM ERROR** `{e}`"
                st.error(err)
                st.session_state.messages.append({"role": "assistant", "content": err})

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown(
    '<div class="footer">◈ <span>·</span> Portfolio Intelligence <span>·</span> '
    '© 2026 <span>·</span> Dulanja Abeysinghe <span>·</span> '
    'LLaMA 3.3 · RAG · Pinecone <span>·</span> ◈</div>',
    unsafe_allow_html=True
)