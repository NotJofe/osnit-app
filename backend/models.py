from pydantic import BaseModel
from typing import Optional

class SiteResult(BaseModel):
    site: str
    url: Optional[str] = None
    found: bool
    source: str            # "sherlock" | "maigret"

class UsernameSearchResponse(BaseModel):
    username: str
    total_found: int
    results: list[SiteResult]
    tools_used: list[str]
    errors: list[str] = []
    duration_ms: int