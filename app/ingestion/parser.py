
import re
from langchain_core.documents import Document

class DocumentParser:

    def clean_text(self, text: str) -> str:
        """Clean and normalize extracted document text."""

        # Remove excessive whitespace
        text = re.sub(r"\s+", " ", text)

        # Remove unwanted control characters
        text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", text)

        return text.strip()

    def parse_documents(
        self,
        documents: list[Document]
    ) -> list[Document]:
        """Clean extracted text while preserving metadata."""

        parsed_documents = []
        for document in documents:

            cleaned_text = self.clean_text(
                document.page_content
            )
            # Skip empty documents
            if not cleaned_text:
                continue

            parsed_document = Document(
                page_content=cleaned_text,
                metadata=document.metadata.copy()
            )

            parsed_documents.append(parsed_document)

        return parsed_documents

# Initialize parser
parser = DocumentParser()
