
# HR Policy RAG Assistant

## 🎯 Problem Statement
Employees waste hours searching through HR policy documents for answers. This RAG (Retrieval Augmented Generation) assistant provides instant, accurate answers from HR documents.

## 🏗️ Architecture
```
User Question
      ↓
Embedding (nomic-embed-text)
      ↓
Vector Search (ChromaDB)
      ↓
Relevant Chunks Retrieved
      ↓
LLM (llama3.2)
      ↓
Answer with Context
```

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Framework | LangChain |
| Embeddings | Ollama (nomic-embed-text) |
| Vector DB | ChromaDB |
| LLM | Ollama (llama3.2) |
| Language | Python 3.13 |

## 📁 Project Structure
```
hr_policy_rag/
├── config/
│   └── settings.py          # Centralized configuration
├── src/
│   ├── document_loader.py   # PDF loading
│   ├── chunker.py           # Text splitting
│   ├── embeddings.py        # Embedding model
│   ├── vector_store.py      # ChromaDB operations
│   └── retriever.py         # QA chain
├── data/
│   └── raw/                  # PDF documents
├── main.py                   # Entry point
├── requirements.txt          # Dependencies
├── .env                      # API keys (not tracked)
└── .gitignore
```

## 🚀 Setup Instructions

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/hr_policy_rag.git
cd hr_policy_rag
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Install & Start Ollama
```bash
brew install ollama
ollama serve
```

### 5. Pull Models (in new terminal)
```bash
ollama pull nomic-embed-text
ollama pull llama3.2
```

### 6. Run Application
```bash
python main.py
```

## 💬 Usage
```
🤖 HR Policy Assistant Ready!
Type 'quit' to exit

You: What is the leave policy?
Assistant: New employees are entitled to 15 days paid leave after completing 6 months.

You: How many days can I work from home?
Assistant: Employees can work from home up to 2 days per week.

You: quit
Goodbye!
```

## ⚙️ Configuration

Edit `config/settings.py` to customize:

| Setting | Default | Description |
|---------|---------|-------------|
| CHUNK_SIZE | 1000 | Characters per chunk |
| CHUNK_OVERLAP | 200 | Overlap between chunks |
| TOP_K | 4 | Number of chunks to retrieve |
| LLM_MODEL | llama3.2 | Ollama LLM model |

## 🧠 Key Learnings

- **Modular Architecture**: Easy to swap components (e.g., change embedding model)
- **Local LLMs**: 100% free, unlimited queries with Ollama
- **Vector Search**: Semantic similarity for accurate retrieval
- **Prompt Engineering**: Custom prompts for grounded answers

## 📈 Future Improvements

- [ ] Add more HR documents
- [ ] Implement source attribution (show page numbers)
- [ ] Add evaluation metrics (RAGAS)
- [ ] Deploy with FastAPI

## 👤 Author

Abhijeet - AI Engineering Portfolio Project

## 📄 License

MIT