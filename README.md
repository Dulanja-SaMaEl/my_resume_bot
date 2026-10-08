# Dulanja Abeysinghe — AI Portfolio Intelligence Bot ✦

An ultra-modern, high-performance conversational AI assistant designed to represent **Dulanja Abeysinghe** (Software Engineer — Backend & Full-Stack Development) to recruiters, hiring managers, and clients.

---

## 🌟 Highlights & Features
- **Futuristic Obsidian Aesthetic**: Translucent glassmorphism, ethereal vertical light beam, architectural coordinate grid, and custom glowing biometric emblem matching agency-grade design.
- **Adaptive Responsive Layout**:
  - **Desktop View**: Sleek floating search capsule, left icon navigation dock, and 4 horizontal suggestion chips.
  - **Mobile View**: Optimized mobile proportions with a clean **2x2 suggestion chip grid** and touch-friendly controls.
- **Dual AI Provider Architecture**: Seamless integration for **Google Gemini** (`gemini-3.8-flash`) and **Groq Cloud** (`openai/gpt-oss-120b`, `qwen/qwen3.8-27b`) with automatic failover.
- **2026 Resume Knowledge Base**: Grounded directly in Dulanja's latest experience at **Biotech Software Solutions** (Hospital LIS), **GrayNode DevOps / NerdTech Labs**, **r-pac Printcare Lanka**, and key projects (**NexusTopUp Engine**, **TechMart Enterprise v2.0**, **Enterprise Pharmacy ERP**, **ShadowTopUp**).

---

## 🚀 Getting Started

### 1. Environment Setup
Copy the example environment configuration:
```powershell
cp .env.example .env
```
Fill in your credentials:
```env
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
PINECONE_API_KEY=your_pinecone_api_key_here
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Run the Application
```powershell
streamlit run app.py
```

---

## 🔑 AI Engine Providers
1. **Groq Cloud Inference**: Blazing-fast responses powered by `openai/gpt-oss-120b` and `qwen/qwen3.8-27b`.
2. **Google Gemini API**: Full integration with `gemini-3.8-flash` with built-in failover protection.
