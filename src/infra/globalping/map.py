"""map info ato a domain obj"""

from datetime import datetime
from src.domain.log import Log


def log_map(data) -> Log:
    """Create Log domain obj"""
    return Log(
        id=0,
        method=data["method"],
        latency=data["latency"],
        location=data["location"],
        timestamp=datetime.now(),
    )
