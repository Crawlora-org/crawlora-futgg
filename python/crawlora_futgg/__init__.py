"""Typed FUT.GG client for the Crawlora hosted API."""

from .platform import FUTGGClient, AsyncFUTGGClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = FUTGGClient
AsyncClient = AsyncFUTGGClient
__version__ = '0.1.0'
DISPLAY_NAME = 'FUT.GG'
PLATFORM = 'futgg'
CONTRACT_REVISION = 'sha256:58acb7f5c28e9e198f589518dfce21418901d0fabd41ee66eb72706a085147c2'

__all__ = [
    "FUTGGClient", "AsyncFUTGGClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
