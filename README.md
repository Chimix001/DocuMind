# DocuMind – AI-Powered Document Chat

**DocuMind** is an AI-powered document assistant that allows users to interact with their documents through natural language conversations.

Instead of manually searching through lengthy documents, users can upload files, ask questions about their contents, and receive context-aware answers generated using **Retrieval-Augmented Generation (RAG)**.

The application combines semantic search, vector databases, cross-encoder reranking, and Large Language Models (LLMs) to retrieve relevant information and generate responses grounded in uploaded documents.

## Live Demo

**Frontend:** [DocuMind – Live Application](https://documind-ai-woad.vercel.app/)

**Backend:** Deployed on Railway.

## Application Preview

<!-- Replace this image path with your actual website screenshot. -->

![DocuMind Application Preview](docs/images/documind-homepage.png)

## Features

- **Document Upload:** Upload PDF, DOCX, and TXT files.
- **Document Processing:** Extract, clean, and split document content into smaller chunks.
- **Semantic Search:** Retrieve relevant document chunks using Hugging Face embeddings and ChromaDB.
- **Cross-Encoder Reranking:** Improve retrieval relevance by reranking retrieved chunks according to their relationship to the user's question.
- **AI-Powered Question Answering:** Generate context-aware answers using Groq-hosted LLMs.
- **Conversational Memory:** Maintain conversation history to support follow-up questions.
- **Document Management:** View and delete uploaded documents.
- **REST API:** FastAPI backend for document ingestion and question answering.
- **Modern Web Interface:** Responsive Next.js frontend for uploading documents and interacting with them through an AI-powered chat interface.

## Architecture

DocuMind follows a Retrieval-Augmented Generation (RAG) architecture, separating the frontend, backend, document processing, retrieval, and response generation components.

### High-Level Application Architecture

The application consists of three primary layers:

1. **Frontend:** Next.js provides the user interface for document uploads, document management, and conversational interactions.
2. **Backend:** FastAPI exposes REST API endpoints and coordinates document processing, retrieval, and response generation.
3. **AI and Retrieval Layer:** Hugging Face embeddings, ChromaDB, Cross-Encoder reranking, and Groq-hosted LLMs power the document question-answering pipeline.

### Document Ingestion Pipeline

When a user uploads a document, the application processes it through the following stages:

1. **Document Loading:** Extract text from PDF, DOCX, and TXT files.
2. **Text Parsing:** Clean and normalize extracted text.
3. **Text Chunking:** Split documents into smaller, overlapping chunks.
4. **Embedding Generation:** Convert text chunks into numerical vector representations using Hugging Face embeddings.
5. **Vector Storage:** Store document embeddings and metadata in ChromaDB.

### Retrieval and Generation Pipeline

When a user asks a question:

1. **Question Processing:** Receive the user's question through the frontend.
2. **Semantic Retrieval:** Search ChromaDB for relevant document chunks.
3. **Reranking:** Use a cross-encoder model to reorder retrieved chunks according to relevance.
4. **Context Preparation:** Combine the most relevant chunks into document context.
5. **Prompt Construction:** Combine document context, conversation history, and the current question.
6. **LLM Generation:** Send the prepared prompt to the Groq-hosted LLM.
7. **Response:** Return the generated answer and source metadata to the frontend.

### Architecture Flow

```text
                  USER
                   |
                   v
          NEXT.JS FRONTEND
                   |
                   | REST API Requests
                   v
             FASTAPI BACKEND
                   |
          +--------+---------+
          |                  |
          v                  v
    DOCUMENT UPLOAD      USER QUESTION
          |                  |
          v                  v
    Document Loader    Semantic Retrieval
          |                  |
          v                  v
      Text Parser       ChromaDB Search
          |                  |
          v                  v
     Text Chunker      Cross-Encoder
          |               Reranking
          v                  |
 Hugging Face Embeddings     |
          |                  |
          v                  v
       ChromaDB <----- Context Preparation
                             |
                             v
                       Prompt + Memory
                             |
                             v
                         Groq LLM
                             |
                             v
                    Context-Aware Answer
                             |
                             v
                     NEXT.JS FRONTEND
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend Framework | Next.js |
| Frontend Language | JavaScript / TypeScript |
| Backend Framework | FastAPI |
| LLM Orchestration | LangChain |
| LLM Provider | Groq |
| Embedding Model | Sentence Transformers |
| Embedding Model Name | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Reranking | Cross-Encoder |
| API Communication | REST API |
| Frontend Deployment | Vercel |
| Backend Deployment | Railway |

## Project Structure

The following is a conceptual representation of the application's main components. Actual filenames may differ depending on the implementation.

```text
DocuMind/
│
├── app/
│   ├── api/
│   │   ├── upload.py
│   │   ├── chat.py
│   │   └── documents.py
│   │
│   ├── generation/
│   │   ├── llm.py
│   │   ├── prompt.py
│   │   └── rag_chain.py
│   │
│   ├── ingestion/
│   │   ├── loader.py
│   │   ├── parser.py
│   │   ├── chunker.py
│   │   └── embedder.py
│   │
│   ├── retrieval/
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   └── reranker.py
│   │
│   ├── memory/
│   │   └── conversation.py
│   │
│   └── main.py
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── public/
│   ├── lib/
│   ├── package.json
│   └── next.config.js
│
├── tests/
│
├── uploads/
├── chroma_db/
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

**Note:** The structure above is illustrative. The `uploads/` and `chroma_db/` directories may be generated locally and should not be committed to GitHub.

## Installation and Setup

### Prerequisites

Ensure you have the following installed:

- Python 3.10 or later
- Node.js and npm
- Git
- A Groq API key

### 1. Clone the Repository

```bash
git clone https://github.com/Chimix001/DocuMind.git

cd DocuMind
```

### 2. Set Up the Backend

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Backend Environment Variables

Create a `.env` file in the backend project root using `.env.example` as a template.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

If your backend uses an allowed-origins environment variable, configure it with your frontend domain:

```env
ALLOWED_ORIGINS=https://your-documind-domain.vercel.app
```

Obtain an API key from [Groq Console](https://console.groq.com/).

**Never commit your `.env` file or expose API keys publicly.**

### 4. Start the FastAPI Backend

From the backend project root, run:

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

FastAPI interactive documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Set Up the Next.js Frontend

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install the frontend dependencies:

```bash
npm install
```

Create a `.env.local` file in the Next.js project directory:

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

This variable tells the frontend where to find the FastAPI backend during local development.

### 6. Start the Next.js Frontend

Run:

```bash
npm run dev
```

The frontend will be available at:

```text
http://localhost:3000
```

## Deployment

DocuMind uses separate hosting platforms for its frontend and backend.

### Frontend – Vercel

The Next.js frontend is deployed using [Vercel](https://vercel.com/).

Configure the following environment variable in your Vercel project:

```env
NEXT_PUBLIC_API_URL=https://your-backend.up.railway.app
```

Replace the example URL with your actual Railway backend URL.

### Backend – Railway

The FastAPI backend is deployed using [Railway](https://railway.com/).

Configure the required backend environment variables in Railway, including:

```env
GROQ_API_KEY=your_groq_api_key
ALLOWED_ORIGINS=https://your-documind-domain.vercel.app
```

The backend must be configured to read `ALLOWED_ORIGINS` and apply it through FastAPI's CORS middleware.

**Security:** Keep private API credentials such as `GROQ_API_KEY` exclusively on the backend. Do not expose them through frontend environment variables.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/upload` | Upload and process a document |
| POST | `/api/chat` | Ask questions about uploaded documents |
| GET | `/api/documents` | Retrieve uploaded document information |
| DELETE | `/api/documents/{document_id}` | Delete a document and its indexed chunks |

### Example Chat Request

```json
{
  "question": "What are the main points discussed in this document?",
  "conversation_id": "your-conversation-id"
}
```

## Current Limitations

- Conversation history is currently stored in memory and is cleared when the backend restarts.
- The current retrieval implementation searches across indexed documents rather than isolating every chat to a selected document.
- Scanned PDFs may require OCR before their contents can be retrieved.
- The application currently uses a single-user development setup without authentication.
- Retrieval quality depends on document extraction, chunking, embedding, and reranking performance.

## Future Improvements

- Persistent conversation storage using SQLite or PostgreSQL.
- Document-specific retrieval and chat sessions.
- Question contextualization for better follow-up question retrieval.
- OCR support for scanned PDFs.
- Streaming LLM responses.
- User authentication and document ownership.
- Improved source citations with page numbers.
- Support for additional document formats.
- Enhanced document management and organization.
- Further deployment and production optimization.

## Contributing

Contributions, suggestions, and improvements are welcome.

If you would like to contribute:

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Submit a pull request.



---

If you find this project useful, consider giving the repository a ⭐.
