import json
import subprocess
import numpy as np
import faiss
import re
from sklearn.feature_extraction.text import TfidfVectorizer
import speech_recognition as sr
import gradio as gr

# --- Load Q&A Data ---
with open("airtel_broadband.json") as f:
    data = json.load(f)

documents = [f"Q: {item['question']}\nA: {item['answer']}" for item in data]

# --- Vectorize with TF-IDF ---
vectorizer = TfidfVectorizer()
doc_vectors = vectorizer.fit_transform(documents).toarray()

# --- Build FAISS Index ---
dimension = doc_vectors.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(doc_vectors))

# --- RAG Functions ---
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

# --- Speech-to-text + QA ---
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

# --- Evaluation Metrics ---
def normalize_text(s):
    return re.sub(r'\W+', ' ', s.lower()).strip()

def exact_match(pred, true):
    return normalize_text(pred) == normalize_text(true)

def f1_score(pred, true):
    pred_tokens = normalize_text(pred).split()
    true_tokens = normalize_text(true).split()
    common = set(pred_tokens) & set(true_tokens)
    if not common:
        return 0.0
    precision = len(common) / len(pred_tokens)
    recall = len(common) / len(true_tokens)
    return 2 * (precision * recall) / (precision + recall)

# --- Evaluation Function ---
def evaluate():
    results = []
    em_total = 0
    f1_total = 0
    for item in data:
        question = item["question"]
        ground_truth = item["answer"]
        generated = answer_query(question)
        em = exact_match(generated, ground_truth)
        f1 = f1_score(generated, ground_truth)
        em_total += em
        f1_total += f1
        results.append(
            f"**Q:** {question}\n**Pred:** {generated}\n**GT:** {ground_truth}\n**EM:** {em}, **F1:** {f1:.2f}\n"
        )
    total = len(data)
    summary = f"\n\n**Overall Exact Match:** {em_total / total:.2f}\n**Overall F1 Score:** {f1_total / total:.2f}"
    return "\n\n".join(results) + summary

# --- Gradio UI ---
with gr.Blocks() as demo:
    gr.Markdown("## 🎤 Airtel Broadband RAG Voice Assistant + 📊 Evaluation")

    with gr.Row():
        audio_input = gr.Audio(type="filepath", label="🎙️ Ask your question")
        audio_output = gr.Markdown()
        submit_btn = gr.Button("Submit Audio")

    submit_btn.click(fn=qa_with_voice, inputs=audio_input, outputs=audio_output)

    gr.Markdown("### 📈 Evaluate Model on Full Dataset")
    eval_button = gr.Button("Run Evaluation")
    eval_output = gr.Textbox(label="Evaluation Results", lines=20, interactive=False)
    eval_button.click(fn=evaluate, outputs=eval_output)

demo.launch()
