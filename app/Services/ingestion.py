from app.Services.document_loader import load_document
from app.Services.chunking import chunk_documents
from app.Services.vector_store import store_documents
from app.Services.embedding import embeddings

def process_document(file_path: str):

    #1. load
    documents = load_document(file_path)
    print("loaded:", len(documents))

    #2. Chunk
    chunks = chunk_documents(documents)
    print("Chunks:", len(chunks))

    #3. Store
    store_documents(chunks, embeddings)
    print("  chunk stored in Pinecone")

    return len(chunks)