from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document

def load_pdf(file_path: str | Path) -> list[Document]:
    path = path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF not found at {path}")
    loader = PyPDFLoader(str(path))
    docs = loader.load()

    for doc in docs:
        doc.metadata["document"] = path.name
        if "page" in doc.metadata:
            doc.metadata["page"] = doc.metadata["page"] + 1
    return docs 
