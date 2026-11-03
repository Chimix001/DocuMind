
from pathlib import Path

from app.ingestion.chunker import chunker
from app.retrieval.vector_store import vector_store


# 1. Locate the PDF
file_path = Path("Text Summarizer.pdf")

if not file_path.exists():
    raise FileNotFoundError(f"File not found: {file_path}")


# 2. Load, parse and split the PDF into chunks
chunks = chunker.chunk_document(str(file_path))

if not chunks:
    raise ValueError("No document chunks were generated.")

# 3. Add metadata to identify the document
document_id = file_path.stem

for chunk in chunks:
    chunk.metadata["document_id"] = document_id
    chunk.metadata["source"] = file_path.name

# 4. Store the chunks in ChromaDB
ids = vector_store.add_documents(chunks)

print(f"Successfully stored {len(chunks)} chunks.")
print(f"Document ID: {document_id}")


# 5. Test similarity search
question = "What is this document about?"

results = vector_store.similarity_search(
    query=question,
    k=3
)

print("\nRetrieved document chunks:")

for index, doc in enumerate(results, start=1):
    print(f"\n--- Result {index} ---")
    print(doc.page_content)
    print("Metadata:", doc.metadata)
