
import shutil
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.ingestion.chunker import chunker
from app.retrieval.vector_store import vector_store


router = APIRouter()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    extension = Path(file.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are supported."
        )

    document_id = str(uuid4())
    safe_filename = f"{document_id}{extension}"
    file_path = UPLOAD_DIR / safe_filename

    try:
        # Save uploaded file
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Load and split document into chunks
        chunks = chunker.chunk_document(str(file_path))

        if not chunks:
            raise ValueError("No readable text found in the document.")

        # Attach document metadata
        for chunk in chunks:
            chunk.metadata["document_id"] = document_id
            chunk.metadata["original_filename"] = file.filename

        # Store chunks in ChromaDB
        vector_store.add_documents(chunks)

        return {
            "message": "Document uploaded and indexed successfully.",
            "document_id": document_id,
            "filename": file.filename,
            "chunks_created": len(chunks)
        }

    except Exception as exc:
        # Remove the saved file if ingestion fails
        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="Document processing failed."
        ) from exc

    finally:
        await file.close()
