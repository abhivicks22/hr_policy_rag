from langchain_ollama import OllamaEmbeddings
from config.settings import EMBEDDING_MODEL

def get_embeddings():
    """Return Ollama embedding model (local)"""
    
    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL
    )
    
    return embeddings