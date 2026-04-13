from fastapi import FastAPI
from app.rag.pipeline import run_rag_pipeline

app = FastAPI()

@app.post("/analyze")
def analyze(data: dict):
    query = data.get("query")
    response = run_rag_pipeline(query)
    return {"response": response}
