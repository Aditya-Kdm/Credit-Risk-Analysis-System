import pinecone
from sentence_transformers import SentenceTransformer
import pandas as pd
import os

model = SentenceTransformer('all-MiniLM-L6-v2')

pinecone.init(api_key=os.getenv("PINECONE_API_KEY"), environment=os.getenv("PINECONE_ENV"))
index = pinecone.Index("credit-risk")

df = pd.read_csv("data/sample_data.csv")

for i, row in df.iterrows():
    text = row['text']
    vec = model.encode(text).tolist()
    index.upsert([(str(i), vec, {"text": text})])
