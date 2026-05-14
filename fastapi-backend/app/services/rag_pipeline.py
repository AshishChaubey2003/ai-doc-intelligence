from typing import Optional, List, Dict, Any
from loguru import logger
from app.config import settings

SYSTEM_PROMPT = """You are an expert document analyst. 
Answer the user's question accurately using ONLY the provided document context. 
If the context does not contain the answer, say so clearly.
Be helpful, concise and accurate."""


async def run_rag_query(
    query: str,
    user_id: int,
    document_ids: Optional[List[int]],
    model: str = "groq",
    max_results: int = 5,
) -> Dict[str, Any]:
    """Main RAG pipeline — extract context from DB and answer with Groq."""

    # Get document text from DB
    context = await get_context_from_db(query, user_id, document_ids)

    if not context:
        return {
            "answer": "No documents found. Please upload a document first!",
            "sources": [],
            "model_used": "groq",
            "tokens_used": 0,
        }

    # Call Groq AI
    result = await _call_groq(query, context["text"])

    return {
        "answer": result["answer"],
        "sources": context["sources"],
        "model_used": result["model_used"],
        "tokens_used": result.get("tokens_used"),
    }


async def get_context_from_db(
    query: str,
    user_id: int,
    document_ids: Optional[List[int]],
) -> Optional[Dict]:
    """Get document text from database."""
    try:
        from app.database import AsyncSessionLocal
        from app.models import Document
        from sqlalchemy import select

        async with AsyncSessionLocal() as db:
            # Build query
            stmt = select(Document).where(
                Document.owner_id == user_id,
                Document.status == "ready",
                Document.extracted_text != None,
            )

            if document_ids:
                stmt = stmt.where(Document.id.in_(document_ids))

            result = await db.execute(stmt)
            docs = result.scalars().all()

            if not docs:
                return None

            # Build context from all selected documents
            context_parts = []
            sources = []

            for doc in docs:
                if doc.extracted_text:
                    # Take first 3000 chars per document
                    text_chunk = doc.extracted_text[:3000]
                    context_parts.append(
                        f"[Document: {doc.original_name}]\n{text_chunk}"
                    )
                    sources.append({
                        "document_id": doc.id,
                        "document_name": doc.original_name,
                        "page": 0,
                        "excerpt": text_chunk[:200],
                        "score": 1.0,
                    })

            if not context_parts:
                return None

            return {
                "text": "\n\n---\n\n".join(context_parts),
                "sources": sources,
            }

    except Exception as e:
        logger.error(f"DB context fetch failed: {e}")
        return None


async def _call_groq(query: str, context: str) -> Dict:
    """Call Groq AI with context and query."""
    try:
        from groq import Groq
        client = Groq(api_key=settings.GROQ_API_KEY)

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": f"DOCUMENT CONTEXT:\n{context}\n\nQUESTION: {query}\n\nANSWER:"
                },
            ],
            max_tokens=1500,
            temperature=0.1,
        )

        return {
            "answer": response.choices[0].message.content,
            "model_used": "groq-llama-3.3-70b",
            "tokens_used": response.usage.total_tokens,
        }

    except Exception as e:
        logger.error(f"Groq failed: {e}")
        return {
            "answer": f"AI error: {str(e)}",
            "model_used": "groq-error",
        }