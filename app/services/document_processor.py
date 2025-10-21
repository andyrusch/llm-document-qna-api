# app/services/document_processor.py

import io
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain.chains import RetrievalQA
from langchain_openai import ChatOpenAI

from app.utils.embeddings import get_embedding_model

def process_document(file_bytes: bytes):
    """Split PDF into chunks and store in FAISS vector store."""
    loader = PyPDFLoader(io.BytesIO(file_bytes))
    docs = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(docs)

    embeddings = get_embedding_model()
    vectorstore = FAISS.from_documents(chunks, embeddings)
    return vectorstore

def answer_question(vectorstore, question: str) -> str:
    """Use LangChain RetrievalQA to answer a question."""
    llm = ChatOpenAI(model="gpt-4-turbo-preview", temperature=0)
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vectorstore.as_retriever()
    )
    result = qa_chain.invoke({"query": question})
    return result["result"]
