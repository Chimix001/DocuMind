
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.ingestion.loader import load_document, load_multiple_documents
from app.ingestion.parser import parser

class DocumentChunker:
    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50,
            length_function=len,
            is_separator_regex=False
        )

    def chunk_document(self, file_path: str):

        # Step 1: Load document
        documents = load_document(file_path)

        # Step 2: Clean extracted text
        parsed_documents = parser.parse_documents(documents)

        # Step 3: Split into chunks
        chunks = self.text_splitter.split_documents(
            parsed_documents
        )

        return chunks

    def chunk_multiple_documents(self, file_paths: list[str]):

        documents = load_multiple_documents(file_paths)

        parsed_documents = parser.parse_documents(documents)

        chunks = self.text_splitter.split_documents(
            parsed_documents
        )

        return chunks
chunker = DocumentChunker()
