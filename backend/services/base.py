from abc import ABC, abstractmethod
from ..models import SiteResult

class SearchTool(ABC):
    name: str = ""

    @abstractmethod
    def available(self) -> bool: ...

    @abstractmethod
    async def search(self, username: str) -> list[SiteResult]: ...