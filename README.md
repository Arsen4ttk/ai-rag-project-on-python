# RAG API MVP

A lightweight backend service implementing a Retrieval-Augmented Generation (RAG) pipeline.

The system allows uploading documents, indexing them into a vector database, and querying them using an LLM with retrieved context.

---

## Features

* Document upload and processing
* Text chunking
* Embedding generation for chunks
* Vector storage using ChromaDB
* Semantic search over documents
* LLM-based answer generation using retrieved context

---

## Architecture

```
Document Upload
      ↓
Chunking
      ↓
Embeddings (HuggingFace: all-MiniLM-L6-v2)
      ↓
ChromaDB (Vector Store)
      ↓
User Query
      ↓
Similarity Search
      ↓
Context Retrieval
      ↓
LLM (Groq / Llama 3)
      ↓
Answer Generation
```

---

## Tech Stack

**Backend**

* FastAPI

**RAG / AI**

* LangChain
* HuggingFace embeddings (all-MiniLM-L6-v2)
* ChromaDB (embedded mode)
* Groq API (Llama 3)

---

## API

### Upload document

```
POST /documents/upload
```

Uploads a document and adds it to the vector index.

---

### Query system

```
POST /query
```

Returns an LLM-generated answer based on relevant retrieved context.

---

## How it works

1. A document is uploaded via API
2. It is split into smaller chunks
3. Each chunk is converted into an embedding vector
4. Vectors are stored in ChromaDB
5. When a user asks a question:

   * the query is embedded
   * similarity search is performed
   * relevant chunks are retrieved
   * context is passed to the LLM
   * final answer is generated

---

## Setup

```bash
git clone <repo-url>
cd rag-api-mvp

cp .env.example .env
pip install -r requirements.txt
uvicorn app.main:app --reload
```

---

## Environment Variables

```
GROQ_API_KEY=your_key_here
```

---

## Notes

* Uses ChromaDB in embedded (local) mode
* Embeddings are computed locally using HuggingFace models
* Focus is a minimal RAG implementation without production overhead
