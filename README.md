# RAG Flask Chatbot

A **Retrieval-Augmented Generation (RAG)** based chatbot built with **Flask** and **Google Gemini**, capable of answering questions using your own text notes. The project integrates **vector search** for relevant context retrieval and provides **markdown-rendered responses** for rich, readable answers.

---

## Features

- **RAG-based question answering** using Google Gemini and custom notes.  
- **Vector store with FAISS** for efficient context retrieval.  
- **Markdown support**: converts responses to HTML with bullet points, tables, and code formatting.  
- **Fallback mechanism**: handles missing answers gracefully.  
- **Multi-session support** using Flask sessions.  
- **Optional source display**: view snippets of documents used in answers.  
- **Extensible notes system**: simply add `.txt` files to the `notes/` folder.  

---

## Tech Stack

- **Backend:** Python, Flask  
- **RAG & NLP:** LangChain, Google Generative AI, FAISS  
- **Frontend:** HTML (Jinja templates)  
- **Vector Search:** FAISS (CPU)  
- **Markdown Rendering:** Python Markdown  
- **Environment Management:** dotenv  

---

## Folder Structure

RAG-Flask-Chatbot/
│
├── app/
│   ├── __init__.py          # Flask app initialization
│   ├── routes.py            # All Flask routes
│   ├── rag_chain.py         # RAG chain and vector store logic
│   └── templates/
│       └── index.html       # Frontend
│
├── notes/                   # Text files used as knowledge base
├── vectorstore_gemini/      # Generated FAISS vector store
├── .env.example             # Sample environment variables
├── .gitignore
├── requirements.txt
├── README.md
└── run.py                   # Entry point to start Flask app

---

## Setup & Installation

1. Clone the repository to your local machine.  
2. Navigate into the project directory.  
3. Create a virtual environment and activate it.  
4. Install all required dependencies from `requirements.txt`.  
5. Copy `.env.example` to `.env` and fill in your API key and secret key.  
6. Ensure the `notes/` folder exists for your text files.  
7. Run the Flask application.  
8. Open the application in your browser at the specified local address.

---

## How to Use

1. Add your `.txt` notes to the `notes/` folder  
2. Ask questions in the chat interface  
3. Responses are generated based on your notes context  
4. Optionally, toggle **“Show Sources”** to see which documents were referenced  

---

## Why This Project is Significant

- Demonstrates **end-to-end RAG architecture** in a real-world web app  
- Integrates **state-of-the-art LLM (Google Gemini)** with **vector search**  
- Useful for **personal knowledge bases, study materials, or company documentation**  
- Cleanly structured for **modularity, scalability, and GitHub portfolio showcase**  

---

## Future Enhancements

- Add **multi-user authentication** and personalized knowledge bases  
- Integrate **real-time updates** to vector store without rebuilding  
- Add **rich frontend** with React or Vue for a more interactive experience  
- Deploy on **cloud platforms** (Heroku, Render, AWS, etc.)  
