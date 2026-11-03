
from langchain_chroma import Chroma
from langchain_core.documents import Document
from app.ingestion.embedder import get_embedding_model
# Configuration
PERSIST_DIRECTORY = "./chroma_db"
COLLECTION_NAME = "document_chat"

class VectorStore:
    def __init__(self):
        self.embedding_model = get_embedding_model()

        self.vector_db = Chroma(
            collection_name=COLLECTION_NAME,
            embedding_function=self.embedding_model,
            persist_directory=PERSIST_DIRECTORY
        )

    def add_documents(self, documents: list[Document]):
        """
        Store document chunks and their embeddings.
        """
        if not documents:
            return []
        ids = self.vector_db.add_documents(documents)

        return ids

    def similarity_search(
        self,
        query: str,
        k: int = 4,
        filter: dict | None = None
    ):
        """
        Retrieve relevant document chunks.
        """
        results = self.vector_db.similarity_search(
            query=query,
            k=k,
            filter=filter
        )

        return results

    def delete_documents(self, document_id: str):
        """Delete all chunks belonging to a document."""
        self.vector_db.delete(
            where={"document_id": document_id}
        )
    def get_collection(self):
        return self.vector_db


# Initialize vector store
vector_store = VectorStore()
