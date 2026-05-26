# Production-Grade GenAI Assistant with RAG

## Project Overview

This project is a simple Retrieval-Augmented Generation (RAG) assistant built using FastAPI, ChromaDB, and Sentence Transformers.

The assistant retrieves relevant information from stored documents and returns responses based on similarity search.

---

# Features

- FastAPI backend
- RAG workflow
- Vector database using ChromaDB
- Local embeddings using Sentence Transformers
- Document chunking
- Semantic search
- API testing with Swagger UI

---

# Tech Stack

- Python
- FastAPI
- ChromaDB
- Sentence Transformers
- Uvicorn

---

# Project Structure

```text
rag-assistant/
│
├── app/
│   ├── main.py
│   │
│   ├── routes/
│   │   └── chat_routes.py
│   │
│   ├── services/
│   │   ├── chunker.py
│   │   ├── embedding_service.py
│   │   ├── index_documents.py
│   │   └── chat_service.py
│   │
│   ├── models/
│   │   └── chat_model.py
│   │
│   ├── vectorstore/
│   │   └── chroma_store.py
│
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
│
├── docs.json
├── requirements.txt
└── README.md

# Installation Process
Step 1: Create Virtual Environment
python -m venv venv
Step 2: Activate Environment
Git Bash
source venv/Scripts/activate
PowerShell
.\venv\Scripts\Activate
Step 3: Install Dependencies
pip install -r requirements.txt
Run Document Indexing
python -m app.services.index_documents
Run FastAPI Server
uvicorn app.main:app --reload
API Documentation

Open:

http://127.0.0.1:8000/docs
Test API

#POST Request:

{
  "message": "How can I reset password?"
}

#Example Response:

{
  "reply": "Users can reset password from settings page."
}

#RAG Workflow

User Question
      ↓
Generate Embedding
      ↓
Search Similar Chunks
      ↓
Retrieve Relevant Context
      ↓
Return Response


# Future Improvements

    Add frontend UI
    Add conversation memory
    Add PDF document upload
    Add authentication
    Integrate OpenAI GPT model