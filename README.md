🎥 YouTube RagBot

A RAG (Retrieval-Augmented Generation) web application that lets you paste any YouTube video URL or Video ID, automatically extracts its transcript, and lets you summarize or chat with the video content in real time.

✨ Features

Chat with Any YouTube Video: Paste a full YouTube URL or an 11-character Video ID.

Multi-Language Transcript Support: Automatically fetches English (en) transcripts and falls back to Hindi (hi) auto-generated captions if English isn't available.

Fast, Context-Aware Q&A: Powered by LangChain, ChromaDB, and Groq (openai/gpt-oss-20b).

Smart Caching: Stores the built RAG chain in session state (and in-memory chains_cache on the FastAPI backend) so embeddings are only generated once per video.

Interactive Streamlit UI: Includes a live video preview (st.video), quick prompt buttons (Summarize Video, Key Takeaways, Main Topics), and chat history.

Modular Architecture: Includes a reusable core pipeline (rag_core.py), an optional FastAPI REST backend (backend.py), and a Streamlit frontend (app.py).

🛠️ Tech Stack

Language: Python 3.10+

LLM & Orchestration: LangChain, Groq API (openai/gpt-oss-20b)

Embeddings & Vector Store: Hugging Face (sentence-transformers/all-MiniLM-L6-v2), ChromaDB

Transcript Extraction: youtube-transcript-api

Frontend: Streamlit

Backend API: FastAPI, Uvicorn

📂 Project Structure

├── rag_core.py         # Core RAG pipeline (transcript fetch, chunking, ChromaDB, LangChain)
├── backend.py          # Optional FastAPI server with /load-video and /ask endpoints
├── app.py              # Streamlit chat interface with live video preview & quick prompts
├── .env                # Environment variables (GROQ_API_KEY) - do not commit!
└── requirements.txt    # Python dependencies


🚀 Getting Started

1. Clone the repository

git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>


2. Install dependencies

pip install streamlit fastapi uvicorn requests python-dotenv youtube-transcript-api langchain-core langchain-text-splitters langchain-huggingface langchain-chroma langchain-groq sentence-transformers


3. Configure environment variables

Create a .env file in the root directory and add your Groq API key:

GROQ_API_KEY=your_groq_api_key_here


💻 Running the App

Option A: Streamlit App (Direct Mode — Recommended for Deployment)

If your app.py imports rag_core directly, simply run:

streamlit run app.py


The app will open in your browser at http://localhost:8501.

Option B: With FastAPI Backend (Optional)

Start the FastAPI server:

uvicorn backend:app --reload


Test the API endpoints directly via Swagger UI at http://127.0.0.1:8000/docs:

POST /load-video — Loads a YouTube URL/ID and caches the RAG chain.

POST /ask — Answers a question using the cached chain for a given video_id.

☁️ Deploying to Streamlit Community Cloud

Push your code to GitHub (make sure .env is in your .gitignore).

Go to share.streamlit.io and connect your repository.

Set app.py as the main file path.

In Advanced settings → Secrets, add:

GROQ_API_KEY = "your_groq_api_key_here"


Click Deploy!

🤝 Feedback & Future Improvements

Add support for more transcript languages and translation fallback.

Add a downloadable transcript / summary viewer.

Persist vector stores across sessions for frequently queried videos.