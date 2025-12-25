
from langchain_chroma import Chroma
from src.embeddings import get_embeddings

PERSIST_DIRECTORY = ".chroma"

def create_vector_store(chunks):
    """Create and save vector store from chunks"""
    
    embeddings = get_embeddings()
    
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=PERSIST_DIRECTORY
    )
    
    print(f"Vector store created with {len(chunks)} chunks")
    return vector_store


def load_vector_store():
    """Load existing vector store"""
    
    embeddings = get_embeddings()
    
    vector_store = Chroma(
        embedding_function=embeddings,
        persist_directory=PERSIST_DIRECTORY
    )
    
    return vector_store