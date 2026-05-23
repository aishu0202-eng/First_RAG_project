from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings

def create_vector_store(chunks):

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="chroma_db"
    )

    return vector_store