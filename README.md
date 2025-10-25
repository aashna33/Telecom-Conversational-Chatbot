📡 Telecom FAQ Voice Assistant using RAG and Ollama

A Retrieval-Augmented Generation (RAG) system that scrapes Airtel Broadband FAQs, stores them in a searchable vector database (FAISS), and answers user queries — both text and voice — using LLaMA 3 through Ollama.
Includes automatic evaluation (Exact Match + F1) and an interactive Gradio UI.

🧠 Project Overview

This project automates FAQ retrieval and intelligent question-answering for a telecom provider.
It combines web scraping, semantic search, LLM-based response generation, and speech-to-text capabilities in one unified pipeline.

🧩 Components
Stage	Script	Description
Data Extraction	code_1.py, code_2.py, code_3.py, code_4.py	Scrape Airtel Broadband & Airtel Thanks App FAQ pages (via BeautifulSoup + Selenium) and save Q–A pairs as JSON
Index Building + RAG	bot3.py	Loads the JSON FAQs, vectorizes them with TF-IDF, and builds a FAISS index for retrieval
LLM Answer Generation	bot3.py / bot4.py	Uses LLaMA 3 (Ollama) to generate contextual answers from retrieved FAQs
Voice Interface	bot4.py	Adds speech recognition (SpeechRecognition + Gradio) for voice-based queries
Evaluation + UI	eval.py	Computes Exact Match & F1 scores for QA quality and hosts a Gradio dashboard
⚙️ Workflow Summary

Web Scraping – Extracts telecom FAQs from Airtel websites and stores them as structured JSON.

Vectorization & Indexing – Converts Q&A pairs into TF-IDF vectors and stores them in a FAISS index for fast retrieval.

RAG Pipeline – Retrieves the most relevant context and passes it to LLaMA 3 via Ollama for precise answer generation.

Voice Interaction – Converts speech → text using Google Speech API, runs the RAG pipeline, and speaks back the answer.

Evaluation Metrics – Automatically computes Exact Match and F1 scores across all FAQs for performance tracking.

🧮 Example Interaction

User (Voice):

“How can I reset my Airtel broadband password?”

System Response:

“You can reset your Airtel broadband password by visiting your router settings or using the Airtel Thanks app under ‘Manage Wi-Fi’.”

📈 Evaluation Metrics
Metric	Description
Exact Match (EM)	Measures if generated answer exactly matches the ground truth
F1 Score	Token-level precision-recall overlap between predicted and actual answers

eval.py computes these scores across all FAQ pairs.

🖥️ Interface Preview

The Gradio UI offers:

🎙️ Upload or record voice input

🧠 LLM-generated text response

📊 Evaluation dashboard with EM and F1 metrics

🧰 Technologies Used

Python 3.10+

BeautifulSoup / Selenium – Web scraping

TF-IDF + FAISS – Semantic vector search

Ollama + LLaMA 3 – Local LLM generation

SpeechRecognition + Gradio – Voice interface

scikit-learn, NumPy, JSON, subprocess – Utilities

⚙️ Installation & Setup
Clone Repository
git clone https://github.com/<your-username>/telecom-rag-voice-assistant.git
cd telecom-rag-voice-assistant

Create Virtual Environment
python -m venv venv


Activate it:

Windows: venv\Scripts\activate

macOS/Linux: source venv/bin/activate

Install Dependencies
pip install -r requirements.txt


If not available:

pip install requests beautifulsoup4 selenium numpy scikit-learn faiss-cpu gradio SpeechRecognition

Install Ollama and LLaMA 3

Download from 👉 https://ollama.ai

Then pull the model:

ollama pull llama3

🚀 How to Run
1️⃣ Scrape FAQs
python code_1.py     # or code_2.py / code_3.py / code_4.py

2️⃣ Run Text Q&A Bot
python bot3.py

3️⃣ Launch Voice Assistant UI
python bot4.py

4️⃣ Evaluate Performance
python eval.py

💡 Key Insights

✅ Combines retrieval + generation for accurate telecom FAQs

🎙️ Supports voice input for a conversational experience

📊 Includes evaluation pipeline (EM & F1) for model assessment

🔍 FAISS-based search ensures low-latency context retrieval

🧱 Modular structure for easy extension to other domains

🔮 Future Enhancements

Integrate real-time text-to-speech for spoken responses

Add multi-language support for regional queries

Fine-tune domain-specific LLM on telecom data

Deploy on Streamlit Cloud / Hugging Face Spaces
