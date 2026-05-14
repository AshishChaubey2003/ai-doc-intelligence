import time
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models import User, Document, QueryLog
from app.schemas import QueryRequest, QueryResponse
from app.auth import get_current_user
from app.services.rag_pipeline import run_rag_query

router = APIRouter(prefix="/api/query", tags=["Query"])


@router.post("/", response_model=QueryResponse)
async def query_documents(
    payload: QueryRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    start_time = time.monotonic()

    if payload.document_ids:
        result = await db.execute(
            select(Document).where(
                Document.id.in_(payload.document_ids),
                Document.owner_id == current_user.id,
            )
        )
        docs = result.scalars().all()
        if len(docs) != len(payload.document_ids):
            raise HTTPException(status_code=404, detail="One or more documents not found")

        not_ready = [d for d in docs if d.status != "ready"]
        if not_ready:
            raise HTTPException(
                status_code=422,
                detail=f"Documents not ready: {[d.id for d in not_ready]}",
            )

    rag_result = await run_rag_query(
        query=payload.query,
        user_id=current_user.id,
        document_ids=payload.document_ids,
        model=payload.model,
        max_results=payload.max_results,
    )

    elapsed_ms = (time.monotonic() - start_time) * 1000

    log = QueryLog(
        user_id=current_user.id,
        query_text=payload.query,
        response_text=rag_result["answer"],
        document_ids=payload.document_ids or [],
        sources=rag_result["sources"],
        model_used=rag_result["model_used"],
        tokens_used=rag_result.get("tokens_used"),
        response_time_ms=elapsed_ms,
    )
    db.add(log)
    await db.commit()
    await db.refresh(log)

    return QueryResponse(
        query=payload.query,
        answer=rag_result["answer"],
        sources=rag_result["sources"],
        model_used=rag_result["model_used"],
        tokens_used=rag_result.get("tokens_used"),
        response_time_ms=elapsed_ms,
        query_id=log.id,
    )


@router.get("/history")
async def query_history(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(QueryLog)
        .where(QueryLog.user_id == current_user.id)
        .order_by(QueryLog.created_at.desc())
        .limit(50)
    )
    logs = result.scalars().all()
    return [
        {
            "id": log.id,
            "query": log.query_text,
            "answer": log.response_text,
            "model": log.model_used,
            "response_time_ms": log.response_time_ms,
            "created_at": log.created_at,
        }
        for log in logs
    ]