# DocuMind – AI-Powered Document Chat

DocuMind is an AI-powered document assistant that allows users to interact with their documents through natural language conversations.

Instead of manually searching through lengthy documents, users can upload files, ask questions about their contents, and receive context-aware answers generated using Retrieval-Augmented Generation (RAG).

The application combines semantic search, vector databases, cross-encoder reranking, and Large Language Models (LLMs) to retrieve relevant information and generate responses grounded in uploaded documents.

<img width="1536" height="1024" alt="AI Document Chat Architecture" src="https://github.com/user-attachments/assets/88a18a16-7667-4ddb-ac1a-79b22a953155" />

## Features

- **Document Upload:** Upload PDF, DOCX, and TXT files.
- **Document Processing:** Extract, clean, and split document content into smaller chunks.
- **Semantic Search:** Retrieve relevant document chunks using Hugging Face embeddings and ChromaDB.
- **Cross-Encoder Reranking:** Improve retrieval relevance by reranking retrieved chunks based on their relationship to the user's question.
- **AI-Powered Question Answering:** Generate context-aware answers using Groq-hosted LLMs.
- **Conversational Memory:** Maintain conversation history to support follow-up questions.
- **Document Management:** View and delete uploaded documents.
- **REST API:** FastAPI backend for document ingestion and question answering.
- **Interactive Interface:** Streamlit frontend for uploading documents and chatting with them.

## Architecture

DocuMind follows a Retrieval-Augmented Generation architecture.

### Document Ingestion Pipeline

When a user uploads a document, the application processes it through the following stages:

1. **Document Loading:** Extract text from PDF, DOCX, and TXT files.
2. **Text Parsing:** Clean and normalize extracted text.
3. **Text Chunking:** Split documents into smaller, overlapping chunks.
4. **Embedding Generation:** Convert text chunks into numerical vector representations using Hugging Face embeddings.
5. **Vector Storage:** Store document embeddings and metadata in ChromaDB.

### Retrieval and Generation Pipeline

When a user asks a question:

1. **Question Processing:** Receive the user's question.
2. **Semantic Retrieval:** Search ChromaDB for relevant document chunks.
3. **Reranking:** Use a cross-encoder model to reorder retrieved chunks according to relevance.
4. **Context Preparation:** Combine the most relevant chunks into document context.
5. **Prompt Construction:** Combine document context, conversation history, and the current question.
6. **LLM Generation:** Send the prepared prompt to the Groq-hosted LLM.
7. **Response:** Return the generated answer and source metadata to the user.

### Architecture Flow

```text
                 DOCUMENT INGESTION

       PDF / DOCX / TXT Upload
                  |
                  v
           Document Loader
                  |
                  v
            Text Parser
                  |
                  v
            Text Chunker
                  |
                  v
         Hugging Face Embeddings
                  |
                  v
              ChromaDB


                QUESTION ANSWERING

              User Question
                  |
                  v
          Conversation History
                  |
                  v
          Semantic Retrieval
                  |
                  v
          Cross-Encoder Reranker
                  |
                  v
            Context Preparation
                  |
                  v
          Prompt + Chat History
                  |
                  v
             Groq LLM
                  |
                  v
          Context-Aware Answer
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM Orchestration | LangChain |
| LLM Provider | Groq |
| Embedding Model | Sentence Transformers |
| Embedding Model Name | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Reranking | Cross-Encoder |
| Backend | FastAPI |
| Frontend | Streamlit |
| API Communication | REST API |

## Project Structure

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
│   └── streamlit_app.py
│
├── test/
│
├── uploads/
├── chroma_db/
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

*Note: The structure above describes the main application modules. The `uploads/` and `chroma_db/` directories are generated locally and should not be committed to GitHub.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Chimix001/DocuMind.git
```

```bash
cd DocuMind
```

### 2. Create a virtual environment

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

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Obtain an API key from [Groq Console](https://console.groq.com/).

**Never commit your `.env` file or expose your API keys publicly.**

### 5. Start the FastAPI backend

From the project root, run:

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

### 6. Start the Streamlit frontend

Open another terminal, activate your virtual environment, and run:

```bash
streamlit run frontend/streamlit_app.py
```

The application will be available at:

```text
http://localhost:8501
```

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
- OCR support for scanned documents.
- Streaming LLM responses.
- User authentication and document ownership.
- Improved source citations with page numbers.
- Support for additional document formats.
- Deployment and production optimization.

## Contributing

Contributions, suggestions, and improvements are welcome.

If you would like to contribute:

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Submit a pull request.

## Author

**Chiamaka (Chimix)**

ML/AI Developer interested in building practical AI applications, LLM-powered systems, and intelligent tools.

GitHub: [@Chimix001](https://github.com/Chimix001)

---

If you find this project useful, consider giving the repository a ⭐.
