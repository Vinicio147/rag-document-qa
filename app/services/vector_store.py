from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings


def create_vector_store(chunks):
    embedding_model = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    vector_store = Chroma(
        persist_directory="vectorstore",
        embedding_function=embedding_model
    )

    vector_store.add_documents(chunks)  # 🔥 ADD instead of overwrite
    vector_store.persist()

    return vector_store

def query_vector_store(query: str):
    embedding_model = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    vector_store = Chroma(
        persist_directory="vectorstore",
        embedding_function=embedding_model
    )

    results = vector_store.similarity_search(query, k=3)

    return results