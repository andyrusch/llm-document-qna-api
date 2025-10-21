# app/util/embeddings.py

from langchain_openai import OpenAIEmbeddings

def get_embedding_model():
    """Return OpenAI embeddings model."""
    return OpenAIEmbeddings(model="text-embedding-3-large")
