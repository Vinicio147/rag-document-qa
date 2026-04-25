from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_pdf(file_path: str):
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    return documents


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    chunks = splitter.split_documents(documents)
    return chunks


def process_pdf(file_path: str):
    docs = load_pdf(file_path)
    chunks = split_documents(docs)

    # 🔥 Add metadata
    for chunk in chunks:
        chunk.metadata["source"] = file_path

    return chunks