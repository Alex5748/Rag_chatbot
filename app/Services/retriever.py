from langchain_pinecone import PineconeVectorStore
from app.Services.embedding import embeddings

INDEX_NAME = "rag-documents"


def get_retriever():

    vector_store = PineconeVectorStore(
        index_name=INDEX_NAME,
        embedding=embeddings
    )

    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 2}
    )