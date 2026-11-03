from pathlib import Path

import docx2txt
from langchain_core.documents import Document
from pypdf import PdfReader


def load_pdf(path: Path) -> list[Document]:
    reader = PdfReader(str(path))
    return [
        Document(
            page_content=page.extract_text() or "",
            metadata={"source": path.name, "page": i},
        )
        for i, page in enumerate(reader.pages)
    ]


def load_docx(path: Path) -> list[Document]:
    text = docx2txt.process(str(path))
    return [Document(page_content=text, metadata={"source": path.name})]


def load_text(path: Path, encoding: str = "utf-8") -> list[Document]:
    text = path.read_text(encoding=encoding)
    return [Document(page_content=text, metadata={"source": path.name})]


# Supported document loaders
LOADER_MAPPING = {
    ".pdf": load_pdf,
    ".docx": load_docx,
    ".txt": load_text,
}


def load_document(file_path: str) -> list[Document]:
    """Load an individual document and return LangChain Document objects."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = path.suffix.lower()
    loader_func = LOADER_MAPPING.get(extension)

    if loader_func is None:
        raise ValueError(f"Unsupported file format: {extension}")

    return loader_func(path)


def load_multiple_documents(file_paths: list[str]) -> list[Document]:
    """Load multiple documents."""
    all_documents = []
    for file_path in file_paths:
        all_documents.extend(load_document(file_path))
    return all_documents