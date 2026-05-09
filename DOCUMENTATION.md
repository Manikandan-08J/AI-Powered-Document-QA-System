# AI-Powered Document Question Answering System
## Complete Project Documentation

---

## 1. Introduction

### 1.1 Project Overview
This project builds an AI-Powered Document Question Answering System using 
Generative AI techniques. The system allows users to upload documents and ask 
natural language questions, receiving accurate answers extracted from the document content.

### 1.2 Problem Statement
Traditional document search requires users to manually read through large documents 
to find answers. This project solves that problem by using AI to automatically 
understand documents and answer questions in plain English.

### 1.3 Objectives
- Build a working RAG (Retrieval-Augmented Generation) pipeline
- Process and index large document collections efficiently
- Provide accurate answers with source references
- Deploy a user-friendly web interface

---

## 2. Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Programming Language | Python 3.13 | Core development |
| Document Processing | LangChain | Loading and chunking documents |
| Embeddings Model | sentence-transformers/all-MiniLM-L6-v2 | Converting text to vectors |
| Vector Database | FAISS | Storing and searching embeddings |
| Language Model | Groq API (Llama 3.1) | Generating answers |
| Web Interface | Streamlit | User-facing application |
| Dataset | SQuAD dev-v1.1.json | Question answering dataset |

---

## 3. System Architecture

The system follows the RAG (Retrieval-Augmented Generation) architecture:

Step 1: Document Ingestion
  - Load raw documents (JSON, PDF, TXT)
  - Extract text content
  - Split into manageable chunks (500 characters, 50 overlap)

Step 2: Embedding Generation
  - Convert each chunk into a vector using sentence-transformers
  - Store vectors in FAISS index
  - Save index to disk for reuse

Step 3: Query Processing
  - User submits a question via web interface
  - Question is converted to a vector
  - FAISS searches for top 3 most similar chunks

Step 4: Answer Generation
  - Relevant chunks are passed to Groq LLM as context
  - LLM generates a natural language answer
  - Answer is displayed to the user with source context

---

## 4. Dataset Description

### Dataset: SQuAD (Stanford Question Answering Dataset)
- File: dev-v1.1.json
- Total articles: 48
- Total paragraphs: 2,067
- Total chunks after processing: 4,522
- Content: Wikipedia articles covering topics like Super Bowl, NFL, history, science

### Data Structure
Each entry contains:
- context: A paragraph of text
- qas: List of questions and answers about the paragraph

---

## 5. Implementation Details

### 5.1 Document Loading and Chunking
- Used LangChain RecursiveCharacterTextSplitter
- Chunk size: 500 characters
- Chunk overlap: 50 characters
- Overlap ensures no information is lost at chunk boundaries

### 5.2 Embedding Model
- Model: sentence-transformers/all-MiniLM-L6-v2
- Embedding dimensions: 384
- Free and runs locally, no API key required
- Fast and accurate for semantic search

### 5.3 Vector Store
- Database: FAISS (Facebook AI Similarity Search)
- Total vectors stored: 4,522
- Search type: Similarity search (cosine distance)
- Returns top 3 most relevant chunks per query

### 5.4 Language Model
- Provider: Groq API
- Model: Llama 3.1 8B Instant
- Temperature: default
- Free tier with generous limits

### 5.5 Web Interface
- Framework: Streamlit
- Features:
  - Chat-style interface
  - Message history
  - Source context viewer
  - Loading spinner

---

## 6. Installation and Setup

### Prerequisites
- Python 3.10 or above
- Internet connection
- Groq API key (free from https://console.groq.com)

### Installation Steps

Step 1: Clone the repository
git clone https://github.com/yourusername/AI-Powered-Document-QA-System.git

Step 2: Install dependencies
pip install groq langchain langchain-community langchain-huggingface faiss-cpu sentence-transformers streamlit python-dotenv

Step 3: Add your API key
Create a .env file and add:
GROQ_API_KEY=your-key-here

Step 4: Run the application
streamlit run app.py

---

## 7. Results and Testing

### Sample Questions and Answers

Q: Who won Super Bowl 50?
A: The Denver Broncos won Super Bowl 50, defeating the Carolina Panthers 24-10.

Q: Where was Super Bowl 50 played?
A: Super Bowl 50 was played at Levi's Stadium in the San Francisco Bay Area at Santa Clara, California.

Q: Who was the MVP of Super Bowl 50?
A: The MVP of Super Bowl 50 was Von Miller, a Denver linebacker who recorded 
   5 solo tackles, 2.5 sacks, and 2 forced fumbles.

Q: What is the capital of France? (Out of context test)
A: The context does not provide information about the capital of France.

### Observations
- System accurately answers questions present in the document
- System correctly identifies when information is not in the document
- Response time is under 3 seconds per question
- Source context is always displayed for transparency

---

## 8. Challenges and Solutions

| Challenge | Solution |
|-----------|----------|
| protobuf version conflict | Switched from Gemini to Groq API |
| Gemini free tier quota exceeded | Used Groq which has better free limits |
| Unicode encoding on Windows | Added encoding=utf-8 to all file operations |
| LangChain import changes | Updated to langchain_text_splitters and langchain_core |

---

## 9. Future Improvements
- Support for PDF and Word document uploads
- Multi-document support
- User authentication
- Conversation memory across sessions
- Deploy to cloud (Streamlit Cloud or Hugging Face Spaces)

---

## 10. Conclusion
This project successfully demonstrates a working RAG-based Question Answering System
using modern Generative AI tools. The system processes over 4,500 text chunks, 
performs semantic search using FAISS, and generates accurate natural language answers 
using the Llama 3.1 language model. The Streamlit web interface makes it accessible 
to non-technical users.

---

## References
- LangChain Documentation: https://docs.langchain.com
- FAISS Documentation: https://faiss.ai
- Groq API: https://console.groq.com
- SQuAD Dataset: https://rajpurkar.github.io/SQuAD-explorer
- Sentence Transformers: https://www.sbert.net
- Streamlit Documentation: https://docs.streamlit.io
