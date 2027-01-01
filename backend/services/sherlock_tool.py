import asyncio, re, shutil
from .base import SearchTool
from ..models import SiteResult
from .. import config

# Sherlock prints found hits as:  [+] SiteName: https://...
FOUND_RE = re.compile(r"^\[\+\]\s+(.+?):\s+(https?://\S+)")

class SherlockTool(SearchTool):
    name = "sherlock"

    def available(self) -> bool:
        return shutil.which("sherlock") is not None

    async def search(self, username: str) -> list[SiteResult]:
        if not self.available():
            raise RuntimeError("sherlock not installed")

        cmd = [
            "sherlock", username,
            "--print-found", "--no-color",
            "--timeout", str(config.SHERLOCK_TIMEOUT),
        ]
        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        try:
            stdout, _ = await asyncio.wait_for(
                proc.communicate(),
                timeout=config.SHERLOCK_TIMEOUT + 15,
            )
        except asyncio.TimeoutError:
            proc.kill()
            raise RuntimeError("sherlock timed out")

        text = stdout.decode(errors="ignore")
        results: list[SiteResult] = []
        for line in text.splitlines():
            m = FOUND_RE.match(line.strip())
            if m:
                results.append(SiteResult(
                    site=m.group(1).strip(),
                    url=m.group(2).strip(),
                    found=True,
                    source=self.name,
                ))
        return results