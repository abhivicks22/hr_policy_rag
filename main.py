from src.document_loader import load_documents
from src.chunker import chunk_documents
from src.vector_store import create_vector_store, load_vector_store
from src.retriever import ask_question
from config.settings import DATA_PATH
import os

def ingest_documents():
    """Ingest PDFs into vector store"""
    print("📄 Loading documents...")
    docs = load_documents(DATA_PATH)
    
    print("✂️ Chunking documents...")
    chunks = chunk_documents(docs)
    
    print("💾 Creating vector store...")
    create_vector_store(chunks)
    
    print("✅ Ingestion complete!")

def query_mode():
    """Interactive query mode"""
    print("\n🤖 HR Policy Assistant Ready!")
    print("Type 'quit' to exit\n")
    
    while True:
        question = input("You: ")
        if question.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        answer = ask_question(question)
        print(f"\nAssistant: {answer}\n")

if __name__ == "__main__":
    # Check if vector store exists
    if not os.path.exists(".chroma"):
        ingest_documents()
    
    query_mode()