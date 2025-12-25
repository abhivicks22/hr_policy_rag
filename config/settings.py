import os
from dotenv import load_dotenv

load_dotenv()

# Chunking
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Models (Ollama - local)
EMBEDDING_MODEL = "nomic-embed-text"
LLM_MODEL = "llama3.2"

# Retrieval
TOP_K = 4

# Paths
DATA_PATH = "data/raw"