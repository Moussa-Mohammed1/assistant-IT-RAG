from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_documents(
    documents: list[Document],
    chunk_size: int = 1000,
    chunk_overlap: int = 150,
) -> list[Document]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=[
            "\n\n",
            "\n/Standard",
            "\n/Renforcé",
            "\n/Renfor cé",
            "\n>>",
            "\n*",
            "\n",
            ". ",
            " ",
            "",
        ]
    )

    chunks = splitter.split_documents(documents)
    cleaned_chunks: list[Document] = []
    for idx, chunk in enumerate(chunks):
        text = chunk.page_content.strip()
        if len(text) < 50:
            continue
        chunk.page_content = text
        chunk.metadata["chunk_index"] = idx 
        cleaned_chunks.append(chunk)
        
    return cleaned_chunks