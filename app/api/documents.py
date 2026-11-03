
from pathlib import Path

from fastapi import APIRouter, HTTPException

from app.retrieval.vector_store import vector_store


router = APIRouter()

UPLOAD_DIR = Path("uploads")


@router.get("/documents")
def list_documents():

    collection = vector_store.get_collection()

    stored_data = collection.get(
        include=["metadatas"])

    documents = {}

    for metadata in stored_data.get("metadatas") or []:

        if not metadata:
            continue

        document_id = metadata.get("document_id")

        if not document_id:
            continue

        if document_id not in documents:
            documents[document_id] = {
                "document_id": document_id,
                "filename": metadata.get("original_filename"),
                "chunks": 0
            }

        documents[document_id]["chunks"] += 1

    return {
        "total_documents": len(documents),
        "documents": list(documents.values())
    }


@router.delete("/documents/{document_id}")
def delete_document(document_id: str):

    collection = vector_store.get_collection()

    stored_data = collection.get(
        where={"document_id": document_id},
        include=["metadatas"]
    )

    if not stored_data.get("ids"):
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    # Delete associated vectors
    collection.delete(
        where={"document_id": document_id}
    )

    # Delete original uploaded file
    for metadata in stored_data.get("metadatas") or []:

        if not metadata:
            continue

        filename = metadata.get("original_filename")

        if filename:
            extension = Path(filename).suffix.lower()
            file_path = UPLOAD_DIR / f"{document_id}{extension}"
            file_path.unlink(missing_ok=True)
            break

    return {
        "message": "Document deleted successfully.",
        "document_id": document_id
    }
