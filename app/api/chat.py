
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.generation.rag_chain import generate_answer

router = APIRouter()


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=5000)
    conversation_id: str = Field(min_length=1)


@router.post("/chat")
def chat_with_document(request: ChatRequest):

    try:
        response = generate_answer(
            request.question,
            request.conversation_id
        )

        return {
            "question": request.question,
            "answer": response["answer"],
            "sources": response["sources"],
            "conversation_id": response["conversation_id"]
        }

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Unable to generate an answer."
        ) from exc
