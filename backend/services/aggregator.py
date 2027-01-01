import asyncio, time
from .base import SearchTool
from .sherlock_tool import SherlockTool
from .maigret_tool import MaigretTool
from ..models import SiteResult, UsernameSearchResponse

class UsernameAggregator:
    def __init__(self, tools: list[SearchTool] | None = None):
        self.tools = tools or [SherlockTool(), MaigretTool()]

    async def search(self, username: str) -> UsernameSearchResponse:
        start = time.time()
        used: list[str] = []
        errors: list[str] = []
        coros = []

        for tool in self.tools:
            if not tool.available():
                errors.append(f"{tool.name}: not installed")
                continue
            used.append(tool.name)
            coros.append(self._run(tool, username, errors))

        result_lists = await asyncio.gather(*coros) if coros else []
        merged = self._merge(result_lists)

        return UsernameSearchResponse(
            username=username,
            total_found=len(merged),
            results=merged,
            tools_used=used,
            errors=errors,
            duration_ms=int((time.time() - start) * 1000),
        )

    async def _run(self, tool: SearchTool, username: str, errors: list[str]):
        try:
            return await tool.search(username)
        except Exception as e:
            errors.append(f"{tool.name}: {e}")
            return []

    @staticmethod
    def _merge(result_lists) -> list[SiteResult]:
        seen = {}
        for results in result_lists:
            for r in results:
                key = (r.url.rstrip("/").lower() if r.url else f"site:{r.site.lower()}")
                if key in seen:
                    continue
                seen[key] = r
        return list(seen.values())