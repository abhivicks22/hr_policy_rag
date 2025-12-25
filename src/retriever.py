from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from src.vector_store import load_vector_store
from config.settings import LLM_MODEL

def get_retriever():
    """Create retriever from vector store"""
    vector_store = load_vector_store()
    retriever = vector_store.as_retriever(search_kwargs={"k": 4})
    return retriever

def format_docs(docs):
    """Format retrieved documents"""
    return "\n\n".join(doc.page_content for doc in docs)

def get_qa_chain():
    """Create QA chain with LLM"""
    
    # Prompt
    prompt = ChatPromptTemplate.from_template("""Use the following context to answer the question.
If the answer is not in the context, say "I don't have information about that in the HR documents."

Context: {context}

Question: {question}

Answer:""")
    
    # LLM
    llm = ChatOllama(model=LLM_MODEL)
    
    # Retriever
    retriever = get_retriever()
    
    # Chain (LCEL - modern approach)
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return chain

def ask_question(question):
    """Ask a question and get answer"""
    chain = get_qa_chain()
    response = chain.invoke(question)
    return response