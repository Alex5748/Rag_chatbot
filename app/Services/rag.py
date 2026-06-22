# services/rag.py

from app.Services.retriever import get_retriever
from app.Services.llm import generate_answer


def answer_question(question: str):

    retriever = get_retriever()

    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    answer = generate_answer(
        question,
        context
    )

    return {
        "answer": answer,
        "sources": [
            doc.metadata
            for doc in docs
        ]
    }
