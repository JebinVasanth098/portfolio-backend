import logging

from fastapi import APIRouter, HTTPException  # type: ignore[import-not-found]
from app.schemas.ask import AskIn, AskOut
from app.services import gemini, content, retriever

router = APIRouter(prefix="/api", tags=["ask"])
logger = logging.getLogger(__name__)


@router.post("/ask", response_model=AskOut)
async def ask(body: AskIn):
    message = body.message.strip()

    try:
        matches = await retriever.retrieve_site_chunks(message)
        site_context = "\n\n".join(
            f"## {item['source']}\n{item['text']}"
            for item in matches
        ) or "No relevant site content was found."

        answer = await gemini.answer(
            message=message,
            history=[item.model_dump() for item in body.history],
            site_context=site_context,
        )
    except Exception:
        logger.exception("Error generating answer from Gemini API")
        raise HTTPException(
            status_code=500,
            detail="Error generating answer from Gemini API",
        )

    return {"answer": answer}
