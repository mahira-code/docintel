# 📄 DocIntel — Local RAG Document Intelligence System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-red)
![ChromaDB](https://img.shields.io/badge/ChromaDB-VectorDB-purple)
![Ollama](https://img.shields.io/badge/Ollama-LocalLLM-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

### AI-powered document intelligence using Retrieval-Augmented Generation (RAG)

Upload PDFs → Ask Questions → Get Context-Grounded Answers

</div>

---

# 🚀 Overview

DocIntel is a fully local Retrieval-Augmented Generation (RAG) application that enables users to query PDF documents using natural language.

The system extracts text from uploaded PDFs, converts them into semantic embeddings, stores them in a vector database, retrieves relevant chunks based on user queries, and generates grounded answers using a local Large Language Model (LLM) powered by Ollama.

Unlike traditional chatbot wrappers, DocIntel demonstrates a complete modern AI engineering workflow including:

- document ingestion
- semantic chunking
- vector similarity search
- local LLM inference
- FastAPI backend
- Streamlit frontend
- prompt injection guardrails

The entire system runs locally without requiring paid OpenAI APIs.

---

# ✨ Features

## 📂 Document Processing
- Upload PDF documents
- Automatic text extraction
- Semantic chunking with overlap

## 🧠 Retrieval-Augmented Generation (RAG)
- Local embeddings using Sentence Transformers
- ChromaDB vector storage
- Similarity-based retrieval
- Context-grounded answers

## 🤖 Local LLM Integration
- Ollama-powered local inference
- No cloud API dependency
- Privacy-friendly architecture

## 🌐 Full Stack Application
- FastAPI backend APIs
- Streamlit frontend dashboard
- Interactive question-answer workflow

## 🔐 Safety Features
- Prompt injection detection
- Query validation
- Pydantic schemas

---

# 🧠 System Architecture

```text
                ┌────────────────────┐
                │   PDF Document     │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │  Text Extraction   │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │  Text Chunking     │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ SentenceTransformer│
                │    Embeddings      │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │     ChromaDB       │
                │   Vector Store     │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Similarity Search  │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │   Ollama LLM       │
                │  (Mistral/Llama3)  │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Grounded Response  │
                └────────────────────┘

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/mahira-code/docintel-rag.git
cd docintel-rag
```

---

## 2️⃣ Create Conda Environment

```bash
conda create -n docintel python=3.11 -y
conda activate docintel
```

---

## 3️⃣ Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

# 🤖 Install Ollama (macOS)

```bash
brew install ollama
```

---

# 🧠 Download Local LLM

## Recommended Model

```bash
ollama pull mistral
```

## Optional Models

```bash
ollama pull llama3
ollama pull phi3
```

---

# ▶️ Run the Application

You need 3 terminals running simultaneously.

---

# 🖥️ Terminal 1 — Start Ollama

```bash
ollama serve
```

If you see:

```text
address already in use
```

Ollama is already running.

---

# 🖥️ Terminal 2 — Start FastAPI Backend

```bash
conda activate docintel

PYTHONPATH=. python -m uvicorn api.main:app --reload
```

Open API docs:

```text
http://127.0.0.1:8000/docs
```

---

# 🖥️ Terminal 3 — Start Streamlit Frontend

```bash
conda activate docintel

streamlit run frontend/app.py
```

---

# 🌐 Access Application

## FastAPI Swagger Docs

```text
http://127.0.0.1:8000/docs
```

## Streamlit Frontend

```text
http://localhost:8501
```

---

# 🧪 Quick Test

## Test Ollama

```bash
ollama run mistral
```

Example prompt:

```text
What is Retrieval-Augmented Generation?
```

Exit:

```text
/bye
```

---

# ✅ Verify Backend

```bash
curl http://127.0.0.1:8000/health
```

Expected response:

```json
{"status":"ok"}
```