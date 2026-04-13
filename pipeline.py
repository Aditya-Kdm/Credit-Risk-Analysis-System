from app.rag.retriever import retrieve_docs
from app.rag.generator import generate_response

def run_rag_pipeline(query):
    docs = retrieve_docs(query)
    response = generate_response(query, docs)
    return response
