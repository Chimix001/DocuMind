from app.retrieval.vector_store import VectorStore
class Retrieval:
    def __init__(self):
        # Initialize ChromaDB
        self.vector_store = VectorStore()

        # Configure retriever
        self.retriever = self.vector_store.get_collection().as_retriever(
            search_type="similarity",
            search_kwargs={"k": 3}
        )

    def retrieve_documents(self, question: str):
        """
        Retrieve the most relevant document chunks
        based on the user's question."""

        documents = self.retriever.invoke(question)

        return documents

# Initialize retrieval
retrieval = Retrieval()
