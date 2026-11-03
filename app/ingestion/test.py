from chunker import chunker

chunks = chunker.chunk_document(
    "Text Summarizer.pdf"
)

print(f"Total chunks: {len(chunks)}")

for i, chunk in enumerate(chunks[:3]):
    print(f"\nChunk {i + 1}")
    print("Content:", chunk.page_content[:200])
    print("Metadata:", chunk.metadata)