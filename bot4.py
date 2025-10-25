import json
import subprocess
import numpy as np
import faiss
from sklearn.feature_extraction.text import TfidfVectorizer
import speech_recognition as sr
import gradio as gr

with open("airtel_broadband.json") as f:
    data = json.load(f)

documents = [f"Q: {item['question']}\nA: {item['answer']}" for item in data]

vectorizer = TfidfVectorizer()
doc_vectors = vectorizer.fit_transform(documents).toarray()

dimension = doc_vectors.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(doc_vectors))

def retrieve(query, top_k=1):
    query_vec = vectorizer.transform([query]).toarray()
    D, I = index.search(query_vec, top_k)
    return [documents[i] for i in I[0]]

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

def qa_with_voice(audio):
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio) as source:
        audio_data = recognizer.record(source)
    try:
        query = recognizer.recognize_google(audio_data)
        print(f"You said: {query}")
        answer = answer_query(query)
        return f"**You asked:** {query}\n\n**Answer:** {answer}"
    except sr.UnknownValueError:
        return "Sorry, I could not understand the audio."
    except sr.RequestError:
        return "Could not connect to the speech recognition service."


gr.Interface(
    fn=qa_with_voice,
    inputs=gr.Audio(type="filepath", label="Upload or record your question"),
    outputs="markdown",
    title="Airtel Broadband Q&A (Voice Assistant)",
    description="Ask your Airtel broadband-related questions by speaking into the mic.",
    theme="default").launch(share=True)  