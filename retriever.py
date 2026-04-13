import pinecone
from sentence_transformers import SentenceTransformer
import os

model = SentenceTransformer('all-MiniLM-L6-v2')

def retrieve_docs(query):
    pinecone.init(api_key=os.getenv("PINECONE_API_KEY"), environment=os.getenv("PINECONE_ENV"))
    index = pinecone.Index("credit-risk")

    query_vec = model.encode(query).tolist()
    results = index.query(vector=query_vec, top_k=3, include_metadata=True)

    return [match['metadata']['text'] for match in results['matches']]
