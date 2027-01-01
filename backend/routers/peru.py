from fastapi import APIRouter, HTTPException
from .. import config

router = APIRouter(prefix="/api/peru", tags=["peru"])

@router.get("/ruc/{ruc}")
async def query_ruc(ruc: str):
    if not ruc.isdigit() or len(ruc) != 11:
        raise HTTPException(400, "RUC must be 11 digits")
    if not config.APISTED_API_KEY:
        raise HTTPException(503, "APISTED_API_KEY not configured")
    # TODO: call ApisTED RUC endpoint, map to a normalized response
    return {"status": "not_implemented"}