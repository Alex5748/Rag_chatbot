import os
from langchain_pinecone import PineconeVectorStore
from dotenv import load_dotenv



load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY

INDEX_NAME = "rag-documents"


def store_documents(chunks, embeddings):

    vector_store = PineconeVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings,
        index_name=INDEX_NAME
    )

    return vector_store