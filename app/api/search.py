from fastapi import APIRouter
from app.schemas.payload import AskRequest, AskResponse
from app.services.rag_service import rag_service

router = APIRouter()


@router.post("/ask", response_model=AskResponse)
async def ask_question(request: AskRequest):
    answer, sources = rag_service.ask_question(request.query)

    return AskResponse(
        answer=answer,
        sources=sources
    )