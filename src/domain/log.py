"""Log entity for the application."""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class Log:
    """Log entity for the application."""
    id : int
    method: str
    latency: float
    timestamp: datetime = field(default_factory=datetime.now)
