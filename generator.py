from transformers import pipeline

generator = pipeline("text-generation", model="meta-llama/Llama-2-7b-chat-hf")

def generate_response(query, docs):
    context = " ".join(docs)
    prompt = f"Context: {context}\nQuestion: {query}\nAnswer:"

    result = generator(prompt, max_length=300)
    return result[0]['generated_text']
