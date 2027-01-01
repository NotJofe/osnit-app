from fastapi import APIRouter, HTTPException, Query
from ..services.aggregator import UsernameAggregator
from ..models import UsernameSearchResponse
from .. import db

router = APIRouter(prefix="/api/username", tags=["username"])
aggregator = UsernameAggregator()

@router.get("/search", response_model=UsernameSearchResponse)
async def search(username: str = Query(..., min_length=1, max_length=64)):
    resp = await aggregator.search(username)
    db.save_search("username", username, resp.model_dump())
    return resp