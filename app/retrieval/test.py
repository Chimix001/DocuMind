from app.retrieval.reranker import reranker

question = "What is the document about?"

documents = reranker.rerank(question)

for i, doc in enumerate(documents, 1):
    print(f"\nDocument {i}")
    print(doc.page_content)
    print(doc.metadata)