import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from groq import Groq

# LangChain Imports
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

app = Flask(__name__)
CORS(app)

# ---------------------------------------------------------
# 🔑 CONFIGURATION
# ---------------------------------------------------------
GROQ_API_KEY = "PASTE_YOUR_KEY_HERE"
client = Groq(api_key=GROQ_API_KEY)

# Back to the general memory file
MEMORY_FILE = "brain_memory.txt"
vector_store = None

# ---------------------------------------------------------
# 🧠 BRAIN LOGIC (Standard RAG)
# ---------------------------------------------------------
def load_brain():
    global vector_store
    
    # 1. Create file if it doesn't exist
    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            f.write("")
        print("👶 Brain is empty. Waiting for training...")
        vector_store = None
        return

    # 2. Read the file
    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        text = f.read()

    if not text.strip():
        vector_store = None
        return

    print("🧠 Updating Brain with latest memories...")
    
    # 3. Standard Text Splitting (Good for general facts)
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = text_splitter.create_documents([text])

    # 4. Create Embeddings
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vector_store = FAISS.from_documents(docs, embeddings)
    print("✅ Brain Updated!")

# Initialize on startup
load_brain()

# ---------------------------------------------------------
# 🌐 ROUTES
# ---------------------------------------------------------
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('.', path)

@app.route('/teach', methods=['POST'])
def teach():
    data = request.json
    fact = data.get('fact')
    
    if not fact: return jsonify({"error": "No fact provided"}), 400

    # Append new fact to file
    with open(MEMORY_FILE, "a", encoding="utf-8") as f:
        f.write(fact + "\n")
    
    # Retrain immediately
    load_brain()
    return jsonify({"reply": "Thanks! I've memorized that."})

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message')
    history = data.get('history', [])

    # Check if brain is empty
    if vector_store is None:
        return jsonify({"reply": "I don't know anything yet! Switch to 'Training Mode' to teach me."})

    # Search for relevant memories (Standard k=3 is fine for facts)
    results = vector_store.similarity_search(user_message, k=3)
    context_text = "\n\n".join([doc.page_content for doc in results])

    # -----------------------------------------------------
    # 🤖 STANDARD AI PROMPT (Reverted)
    # -----------------------------------------------------
    system_prompt = f"""
    You are a helpful learning AI. Answer the user's question ONLY using the context below.
    
    --- MEMORY CONTEXT ---
    {context_text}
    --- END MEMORY ---

    If the answer is not in the Memory Context, strictly say: "I haven't learned that yet."
    Do not hallucinate or make up facts.
    """

    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(history)
    messages.append({"role": "user", "content": user_message})

    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )
        reply = completion.choices[0].message.content
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}"}), 500

if __name__ == '__main__':
    print("🚀 Standard RAG Server started! http://127.0.0.1:3000")
    app.run(port=3000, debug=True)