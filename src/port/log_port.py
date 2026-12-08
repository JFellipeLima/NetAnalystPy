"""Logs port for the application."""

from typing import Protocol
from src.domain.log import Log


class LogPort(Protocol):
    """Log port for the application."""

    def get_logs(self, domain: int) -> list[Log]:
        """Get logs for the given domain."""
        raise NotImplementedError
