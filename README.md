# AI-Powered Document Question Answering System

## Project Overview
This project implements a Retrieval-Augmented Generation (RAG) system that allows users to ask questions about documents and get accurate AI-powered answers.

## How It Works
1. Documents are loaded and split into chunks
2. Chunks are converted into embeddings using sentence-transformers
3. Embeddings are stored in a FAISS vector database
4. User asks a question via the web interface
5. System finds the most relevant chunks
6. Groq LLM (Llama 3) generates an accurate answer

## Tech Stack
- Python 3.13
- LangChain — document processing
- FAISS — vector database
- HuggingFace sentence-transformers — embeddings
- Groq API (Llama 3) — language model
- Streamlit — web interface

## Dataset
SQuAD (Stanford Question Answering Dataset) — dev-v1.1.json
- 2067 paragraphs extracted
- 4522 chunks created

## How To Run
1. Install dependencies:
pip install groq langchain langchain-community langchain-huggingface faiss-cpu sentence-transformers streamlit

2. Add your Groq API key in app.py

3. Run the app:
streamlit run app.py

## Project Structure
- app.py — main Streamlit web application
- faiss_index/ — saved vector database
- ext/ — dataset files
- notebook.ipynb — development notebook
