from langchain_community.cross_encoders import HuggingFaceCrossEncoder
from langchain_classic.retrievers.document_compressors import CrossEncoderReranker
from langchain_classic.retrievers.contextual_compression import ContextualCompressionRetriever
# Initialize and use your compressor
from app.retrieval.retriever import Retrieval


class Reranker:
    def __init__(self):
        # Initialize your existing vector retriever
        self.retrieval = Retrieval()

        # Initialize the cross-encoder model
        self.cross_encoder = HuggingFaceCrossEncoder(
            model_name="cross-encoder/ms-marco-MiniLM-L-6-v2" )

        # Configure the reranking component
        self.compressor = CrossEncoderReranker(
            model=self.cross_encoder, top_n=3)

        # Wrap the original retriever with the reranker
        self.compression_retriever = ContextualCompressionRetriever(
            base_compressor=self.compressor,
            base_retriever=self.retrieval.retriever)

    def rerank(self, question: str, document_ids: list[str] | None = None):
        """Retrieve and rerank document chunks based on the question."""
        if not document_ids:
            return self.compression_retriever.invoke(question)

        filtered_retriever = self.retrieval.vector_store.get_collection().as_retriever(
            search_type="similarity",
            search_kwargs={
                "k": 3,
                "filter": {"document_id": {"$in": document_ids}}
            }
        )
        filtered_compression_retriever = ContextualCompressionRetriever(
            base_compressor=self.compressor,
            base_retriever=filtered_retriever
        )
        return filtered_compression_retriever.invoke(question)


reranker = Reranker()
