import asyncio, json, shutil
from .base import SearchTool
from ..models import SiteResult
from .. import config

class MaigretTool(SearchTool):
    name = "maigret"

    def available(self) -> bool:
        return shutil.which("maigret") is not None

    async def search(self, username: str) -> list[SiteResult]:
        if not self.available():
            raise RuntimeError("maigret not installed")

        cmd = [
            "maigret", username,
            "--json", "ndjson",
            "--no-progressbar", "--no-color",
            "--timeout", str(config.MAIGRET_TIMEOUT),
        ]
        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        try:
            stdout, _ = await asyncio.wait_for(
                proc.communicate(),
                timeout=config.MAIGRET_TIMEOUT + 30,
            )
        except asyncio.TimeoutError:
            proc.kill()
            raise RuntimeError("maigret timed out")

        text = stdout.decode(errors="ignore")
        results: list[SiteResult] = []
        for line in text.splitlines():
            line = line.strip()
            if not line.startswith("{"):
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            parsed = self._parse_obj(obj)
            if parsed:
                results.append(parsed)
        return results

    @staticmethod
    def _parse_obj(obj: dict):
        # Maigret's ndjson schema has shifted across versions.
        # Be defensive and accept several shapes.
        site = obj.get("site")
        url = obj.get("url")
        found = obj.get("found", obj.get("is_found", obj.get("exists")))

        if isinstance(site, dict):
            site_name = site.get("name")
            url = url or site.get("url")
        else:
            site_name = site

        status = obj.get("status")
        if isinstance(status, dict):
            url = url or status.get("url")
            if found is None:
                found = status.get("status") == "Claimed"

        if not site_name or found is None:
            return None

        return SiteResult(
            site=str(site_name),
            url=url,
            found=bool(found),
            source="maigret",
        )