from fastapi import APIRouter
from pydantic import BaseModel

from app.Services.rag import answer_question

router = APIRouter()


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def chat(request: ChatRequest):

    answer = answer_question(
        request.question
    )

    return answer
