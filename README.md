<!-- BANNER: replace assets/cover.png with a new image (same filename) to change the banner. README never needs editing. -->
<img width="100%" alt="Muhammad Ahsaan Ullah — AI Systems, Agentic Apps & Python Backends" src="assets/cover.png" />

<div align="center">
<br/>

<a href="mailto:dev.ahsaan@gmail.com"><img alt="Email" src="https://img.shields.io/badge/%20-EA4335?style=for-the-badge&logo=gmail&logoColor=white" /></a>
<a href="https://www.linkedin.com/in/mahsaanullah/"><img alt="LinkedIn" src="https://img.shields.io/badge/%20-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
<a href="https://mahsaanullah.online"><img alt="Portfolio" src="https://img.shields.io/badge/%20-0F2A33?style=for-the-badge&logo=googlechrome&logoColor=6FF0E4" /></a>

*Building AI Systems, Agentic Applications & Python Backends*
</div>

---

### ⚡ Recent Deployments & Latest Builds

<!-- RECENT_PROJECTS:START -->
| Project | Tech Core | Focus & Engineering Highlights | Live / Showcase |
| :--- | :--- | :--- | :---: |
| 👁️ **[ScreenOS](https://github.com/MAhsaanUllah/ScreenOS)** | Ai · Byok · FastAPI | Open-source, self-hostable AI resume screening workspace with job-specific rubrics, evidence-backed scoring,... | [Showcase](https://github.com/MAhsaanUllah/ScreenOS) |
| 📄 **[Waraq AI](https://github.com/MAhsaanUllah/WARAQ-AI)** | Ai · Clerk · FastAPI | Multi-tenant RAG system with hybrid retrieval (dense + BM25, RRF), verifiable page-level citations, BYOK LLM... | [Live App](https://waraqai.netlify.app/) |
| 🤖 **[Agent Friday](https://github.com/MAhsaanUllah/agent_friday)** | AI Agents · Desktop Automation · FastAPI | An Autonomous OS-Level Desktop Assistant powered by LangGraph and React. Features a Human-in-the-Loop (HITL)... | [Showcase](https://github.com/MAhsaanUllah/agent_friday) |
<!-- RECENT_PROJECTS:END -->

<!-- PROJECT_CARDS:START -->
<p align="center">
<a href="https://github.com/MAhsaanUllah/ScreenOS"><img width="32%" alt="ScreenOS" src="assets/cards/01-ScreenOS.svg?v=20261202160655" /></a>
<a href="https://github.com/MAhsaanUllah/WARAQ-AI"><img width="32%" alt="WARAQ-AI" src="assets/cards/02-WARAQ-AI.svg?v=20261202155819" /></a>
<a href="https://github.com/MAhsaanUllah/agent_friday"><img width="32%" alt="agent_friday" src="assets/cards/03-agent_friday.svg?v=20261202155459" /></a>
</p>
<!-- PROJECT_CARDS:END -->

---

## 🛠️ About Me

I'm a Computer Science graduate and software engineer focused on building AI applications backed by practical software engineering.

My work centers on Python/FastAPI backends, agentic AI, RAG systems, and multi-tenant SaaS, with additional experience in computer vision and machine learning.

I build systems end-to-end, from API and database architecture to authentication, retrieval pipelines, AI integrations, testing, containerization, and deployment.

- 🤖 **Core Focus:** Agentic AI, RAG Systems, Python/FastAPI Backend Engineering
- ⚙️ **Engineering:** PostgreSQL/RLS, REST APIs, asynchronous workflows, Docker, testing & deployment
- 💼 **Open to:** Software Engineer, AI Engineer, Backend and Automation roles

---

## 🚀 Featured Engineering Projects

### 📄 Waraq AI — Verifiable Document Intelligence & RAG

![Python](https://img.shields.io/badge/Python_3.11+-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![Qdrant](https://img.shields.io/badge/Qdrant-EB4D5D?style=flat)
![React](https://img.shields.io/badge/React_19-61DAFB?style=flat&logo=react&logoColor=black)
![Render](https://img.shields.io/badge/Render-46E3B7?style=flat&logo=render&logoColor=white)

A multi-tenant RAG application designed for source-grounded document Q&A using hybrid retrieval and verifiable citations mapping claims to real PDF page numbers and bounding-box coordinates.

| Component | Technical Implementation Standard |
| :--- | :--- |
| **🌐 Live Sandbox** | [Waraq AI Application](https://waraqai.netlify.app/) |
| **🔍 Hybrid Retrieval** | Dense (`bge-small-en-v1.5`) + Sparse (BM25) fused server-side via Reciprocal Rank Fusion (RRF) |
| **🎯 Verifiable Citations** | Page-boundary-safe chunking with exact `page_number` & bounding-box citation metadata |
| **🔐 Multi-Tenant & BYOK** | Stateless Bring-Your-Own-Key architecture with Clerk JWT tenant isolation |

🔗 **[View System Codebase](https://github.com/MAhsaanUllah/WARAQ-AI)**

---

### 👁️ ScreenOS: Evidence-Backed AI Resume Screening (Open Source)

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-61DAFB?style=flat&logo=react&logoColor=black)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat)

An open-source, self-hostable AI resume screening workspace. Every score comes with quoted evidence from the CV, personal data is redacted before scoring, and a human makes the final decision.

| Component | Technical Implementation Standard |
| :--- | :--- |
| **📋 Job Rubrics** | Job-specific rubrics that define what is scored |
| **🔎 Evidence Scoring** | Scores backed by quoted evidence from the resume |
| **🔒 PII Handling** | PII-aware processing and redaction |
| **🧑‍⚖️ Human Review** | Human-reviewed decisions; the AI does not decide alone |
| **🔑 BYOK** | Bring your own LLM key, self-hostable |

🔗 **[View System Codebase](https://github.com/MAhsaanUllah/ScreenOS)**

---

### 🤖 DispatchAI: Self-Hosted AI Booking Agent (Open Source)

![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat&logo=typescript&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-000000?style=flat)
![n8n](https://img.shields.io/badge/n8n-EA4B71?style=flat&logo=n8n&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat)

An open-source booking agent you run yourself. It answers the phone or chat, books only after the caller clearly confirms, and hands tricky calls to a person.

| Component | Technical Implementation Standard |
| :--- | :--- |
| **✅ Booking Rule** | Books only after an explicit caller confirmation |
| **🔌 MCP Server** | Exposes booking actions through a Model Context Protocol server |
| **🔔 Events** | n8n workflows for booking events |
| **📦 Deployment** | Self-hosted: Windows app and Docker, MIT licensed |

🔗 **[View System Codebase](https://github.com/MAhsaanUllah/DispatchAI)**

---

### 🍽️ TARKABOT — AI-Powered WhatsApp Restaurant Operating System (SaaS)

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React_18-61DAFB?style=flat&logo=react&logoColor=black)
![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?style=flat&logo=supabase&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?style=flat&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white)

A private-beta, multi-tenant B2B SaaS that automates restaurant operations. It intercepts WhatsApp orders via a custom Roman Urdu NLP algorithm and manages them through a real-time Kanban kitchen dashboard and POS terminal. The WhatsApp agent is being moved to Meta's official Cloud API.

| Component | Technical Implementation Standard |
| :--- | :--- |
| **🌐 Live Sandbox** | [TarkaBot Operating System](https://tarkabot.online) |
| **🤖 NLP Layer** | Custom Roman Urdu parser with structural fuzzy matching matrices |
| **🗄️ Core Database** | Multi-tenant PostgreSQL built with strict Row Level Security (RLS) isolation |
| **☁️ DevOps Stack** | Backend on Render, frontend on Vercel, database and auth on Supabase |

🔗 **[View System Codebase Showcase](https://github.com/MAhsaanUllah/TarkaBot-SaaS-Showcase)**

---

### 🤖 Agent Friday — Autonomous OS-Level Desktop Assistant

![LangGraph](https://img.shields.io/badge/LangGraph-0052CC?style=flat&logo=langchain&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React_19-61DAFB?style=flat&logo=react&logoColor=black)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=flat&logo=ollama&logoColor=white)
![Windows](https://img.shields.io/badge/Win32_API-178600?style=flat&logo=windows&logoColor=white)

A locally deployed Windows AI agent built with LangGraph, capable of web research, file operations, terminal execution, and software management with Human-in-the-Loop approval controls for higher-risk actions.

| Component | Technical Implementation Standard |
| :--- | :--- |
| **🤖 Agent Core** | Stateful LangGraph orchestrator with persistent SQLite checkpoint memory (`.db`) |
| **🛡️ Security (HITL)** | 3-Tier Human-in-the-Loop approval gate intercepting higher-risk OS terminal calls |
| **⚡ OS Execution** | Asynchronous non-blocking `subprocess.Popen` execution & regex-based command validation guards |
| **🎨 Stark-HUD UI** | Glassmorphic desktop interface built with React 19, TypeScript, & Tailwind CSS |

🔗 **[View System Codebase](https://github.com/MAhsaanUllah/agent_friday)**

---

### 🛡️ DeepFakeShield — AI Forensic Media Detection System (FYP)

![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat&logo=pytorch&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-61DAFB?style=flat&logo=react&logoColor=black)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat&logo=opencv&logoColor=white)

A Computer Science final-year project for classifying media as Real, Deepfake, or AI-Generated using custom-trained PyTorch CNN models, with FastAPI inference and a React application layer.

| Component | Technical Implementation Standard |
| :--- | :--- |
| **🎯 System Validation** | **95.83%** validation accuracy (XceptionNet-41 on a balanced 600-image validation set) · Frame-level temporal voting |
| **🧠 Model Topology** | Ensemble execution mode (XceptionNet-41 + EfficientNet-B4 + MobileNetV3) |
| **⚙️ Backend Pipeline** | Asynchronous multipart buffer stream routing via FastAPI |
| **🛡️ Memory Defense** | Out-Of-Memory (OOM) crash protection decorators & execution timeouts |

🔗 **[View Model Execution Showcase](https://github.com/MAhsaanUllah/DeepFakeShield-Showcase)**

---

### 🌌 Hackathon Engineering Highlights

* 🔍 **[AuraScout AI](https://github.com/MAhsaanUllah/AuraScout-AI)** — Automated lead-scouting & web intelligence tool: Serper heuristic discovery, Gemini AI schema parsing, BYOK multi-LLM routing (Gemini/Groq/OpenRouter), FastAPI + SQLite.
* 🌌 **[Project Aura](https://github.com/MAhsaanUllah/Project-Aura-Forensic-Hub)** — Forensic reasoning prototype tracking real-time reconstruction of digital artifacts, accelerated via **vLLM + ROCm™ 6.0** for AMD Instinct™ MI300X infrastructure (192GB VRAM). Built for the AMD Global Hackathon 2026.
* 🎓 **[EduMentor Live](https://github.com/MAhsaanUllah/Edumentor-Live)** — Real-time multimodal bilingual tutor leveraging Gemini 2.0 Flash WebSockets and WebRTC bidirectional streaming for low-latency voice and screen context validation. Deployed on Google Cloud Run for the Google Gemini Live API Hackathon.
* 🔒 **[SentinelFix AI](https://github.com/MAhsaanUllah/SentinelFix-AI)** — Multi-agent security remediation prototype built for the GitLab AI Hackathon 2026, combining Claude 3.5 Haiku scanning loops with automated Claude 3.5 Sonnet codebase remediation agents.

### 🤖 Machine Learning & Internship Projects

* 💬 **[Customer Support Chatbot](https://github.com/MAhsaanUllah/customer-support-chatbot)** — NLP customer-support automation: GPT-2 empathetic reply generation with VADER/TextBlob sentiment detection and TF-IDF intent classification. Deployed live on Streamlit Cloud.
* 🛡️ **[Fraud Detection ML](https://github.com/MAhsaanUllah/fraud-detection-ml)** — Final internship project: ensemble anomaly detection (Isolation Forest + K-Means) evaluated on 17.5K job applications (94.2% precision, 91.9% F1 on validation split) with an interactive Streamlit monitoring dashboard.

### 🧾 Also Built

* 🧾 **[ExportShield Pro](https://github.com/MAhsaanUllah/ExportShield-SaaS-Showcase)**: ZATCA-oriented e-invoicing middleware (FastAPI, Next.js, Supabase). Phase 1 validated offline, Phase 2 tested in the ZATCA sandbox. Code is private; the showcase repo documents the design.

---

## 🛠️ Specialized Technical Stack

- **AI & Agentic Systems:** LangGraph, LangChain, PyTorch, RAG Pipelines, Vector Indices (Qdrant, Pinecone, ChromaDB), Computer Vision (OpenCV, MediaPipe).
- **Backend Engineering:** Python, FastAPI, Node.js, PostgreSQL (RLS Design), REST APIs, Asynchronous Workflows, Connection Pooling.
- **Frontend Core:** React 19 / 18, Next.js 14, TypeScript, Tailwind CSS, WebRTC, WebSocket Bidirectional Streaming.
- **DevOps & Cloud:** Docker, GitHub Actions (CI), Google Cloud Run, Render, Vercel, Netlify, Supabase.

---

<div align="center">

### 🤝 Let's Connect & Build

<a href="mailto:dev.ahsaan@gmail.com"><img alt="Email" src="https://img.shields.io/badge/%20-EA4335?style=for-the-badge&logo=gmail&logoColor=white" /></a>
<a href="https://www.linkedin.com/in/mahsaanullah/"><img alt="LinkedIn" src="https://img.shields.io/badge/%20-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
<a href="https://mahsaanullah.online"><img alt="Portfolio" src="https://img.shields.io/badge/%20-0F2A33?style=for-the-badge&logo=googlechrome&logoColor=6FF0E4" /></a>

<br/>

**📍 Pakistan 🇵🇰 · 🟢 Open to Full-Time Remote & Relocation Opportunities**

</div>
