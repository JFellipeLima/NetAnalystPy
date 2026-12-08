"""Logs port for the application."""

from typing import Protocol
from src.domain.log import Log


class MeasurementPort(Protocol):
    """Log port for the application."""

    def measure_domain(self, domain: str, country: str) -> list[Log]:
        """Get logs for the given domain."""
        ...
