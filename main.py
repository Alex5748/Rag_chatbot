from fastapi import FastAPI
from app.api.document_upload import router as ingestion_router
from app.api.chat import router as chat_router

app = FastAPI(title="RAG API")

app.include_router(
    ingestion_router,
    prefix="/api",
    tags=["document_upload"]
)

app.include_router(
    chat_router,
    prefix="/api",
    tags=["chat"]
)
