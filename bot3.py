import json

with open("airtel_broadband.json") as f:
    data = json.load(f)

documents = [f"Q: {item['question']}\nA: {item['answer']}" for item in data]

from sklearn.feature_extraction.text import TfidfVectorizer
vectorizer = TfidfVectorizer()
doc_vectors = vectorizer.fit_transform(documents).toarray()

import faiss
import numpy as np

dimension = doc_vectors.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(doc_vectors))
def retrieve(query, top_k=1):
    query_vec = vectorizer.transform([query]).toarray()
    D, I = index.search(query_vec, top_k)
    return [documents[i] for i in I[0]]
import subprocess

def generate_with_ollama(prompt, model="llama3"):
    result = subprocess.run(
        ["ollama", "run", model],
        input=prompt.encode(),
        stdout=subprocess.PIPE,
    )
    return result.stdout.decode()
def answer_query(query):
    context = retrieve(query)[0]
    prompt = f"""You are a helpful assistant. Use the following context to answer the question.

Context:
{context}

Question: {query}
Answer:"""
    return generate_with_ollama(prompt)
query = input("Ask your question: ")
print(answer_query(query))
