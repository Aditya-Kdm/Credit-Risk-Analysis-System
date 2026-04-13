# Credit Risk Analysis System using Generative AI

## Overview
This project implements an end-to-end Credit Risk Analysis System using:
- RAG (Retrieval-Augmented Generation)
- Pinecone Vector DB
- Open-source LLM (8B/14B compatible via HuggingFace)
- FastAPI backend

## Features
- Financial document ingestion
- Vector embedding + Pinecone storage
- Semantic retrieval
- LLM-based credit risk analysis
- API endpoints for inference

## Setup

### 1. Clone Repo
```
git clone <your-repo>
cd credit-risk-genai
```

### 2. Install Dependencies
```
pip install -r requirements.txt
```

### 3. Environment Variables
Create `.env` file:
```
PINECONE_API_KEY=your_key
PINECONE_ENV=your_env
HUGGINGFACEHUB_API_TOKEN=your_token
```

### 4. Run Ingestion
```
python scripts/ingest.py
```

### 5. Run API
```
uvicorn app.main:app --reload
```

## API Endpoint
POST `/analyze`
```
{
  "query": "Assess credit risk for customer with low income and high liabilities"
}
```

## Tech Stack
- FastAPI
- Pinecone
- HuggingFace Transformers
- LangChain

