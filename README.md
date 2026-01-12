# 🌱 Self-Learning RAG Chatbot

A powerful, local AI chatbot that **learns from your data**. Built with Python, LangChain, and Groq, this bot uses **Retrieval Augmented Generation (RAG)** to answer questions based on your custom text files (notes, documentation, or chat logs) rather than just general knowledge.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Flask](https://img.shields.io/badge/Framework-Flask-green) ![AI](https://img.shields.io/badge/AI-LangChain%20%2B%20Groq-orange)

## 🚀 Key Features

* **🧠 Real-Time Learning:** Teach the bot new facts instantly using the "Training Mode" toggle. It updates its memory (`brain_memory.txt`) without restarting.
* **📂 RAG Architecture:** Uses **FAISS** (Facebook AI Similarity Search) and **HuggingFace Embeddings** to search your local data for accurate answers.
* **⚡ High Speed:** Powered by Groq's LLaMA 3 model for lightning-fast inference.
* **🎭 Digital Clone Mode:** Can be trained on WhatsApp chat logs to mimic a specific person's personality and speaking style.
* **🔒 Private & Local:** Your embedding index runs entirely locally on your machine.

---

## 🛠️ Tech Stack

* **Backend:** Python, Flask
* **LLM API:** Groq (LLaMA 3.3 70B Versatile)
* **Orchestration:** LangChain
* **Vector Database:** FAISS (Local CPU)
* **Embeddings:** `sentence-transformers/all-MiniLM-L6-v2` (HuggingFace)
* **Frontend:** HTML5, CSS3, JavaScript (Vanilla)

---

## 📂 Project Structure

```text
self-learning-chatbot/
│
├── brain_memory.txt          # The AI's long-term memory (starts empty)
├── server.py                 # Main backend application
├── requirements.txt          # Python dependencies
├── .env                      # API Key configuration (GitIgnored)
│
├── index.html                # Chat interface
├── style.css                 # Styling
├── script.js                 # Frontend logic
```
---

## ⚙️ Installation & Setup

Follow these steps to get the bot running on your local machine.

### 1️⃣ Clone the Repository

    git clone https://github.com/BhaveshTupe0603/self-learning-chatbot.git
    cd self-learning-chatbot

### 2️⃣ Create a Virtual Environment (Recommended)

    # Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Mac / Linux
    python3 -m venv venv
    source venv/bin/activate

### 3️⃣ Install Dependencies

    pip install -r requirements.txt

### 4️⃣ Configure API Key

Get a free API Key from Groq Console.

Create a file named `.env` in the root folder.

Add your key inside it:

    GROQ_API_KEY=gsk_your_actual_api_key_here

### 5️⃣ Run the Server

    python server.py

Expected output:

    🚀 Server started! Open this link: http://127.0.0.1:3000

## 📖 How to Use

### 🟢 Mode 1: Self-Learning Assistant

Open http://127.0.0.1:3000 in your browser.

Switch the toggle to **Training Mode** (Green).

Type a fact (example):

    The office wifi password is 'Dev2025'.

Click **Send**.

Switch back to **Chat Mode** (Grey).

Ask:

    What is the wifi password?

The bot will retrieve the answer from memory.

### 🎭 Mode 2: Digital Clone (Advanced)

To make the bot act like a specific person (e.g., Rahul):

Export a WhatsApp chat to a text file.

Rename it to `whatsapp.txt` and place it in the project folder.

Open `server.py` and update:

    MEMORY_FILE = "whatsapp.txt"
    TARGET_PERSON = "Rahul"

Restart the server. The bot will now answer questions using that person's memories and speaking style.

## 🤝 Contributing

Fork the Project

Create your Feature Branch:

    git checkout -b feature/AmazingFeature

Commit your Changes:

    git commit -m "Add some AmazingFeature"

Push to the Branch:

    git push origin feature/AmazingFeature

Open a Pull Request

## 📄 License

Distributed under the MIT License. See LICENSE for more information.

