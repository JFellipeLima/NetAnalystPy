"""Domain entities for the application."""

from dataclasses import dataclass, field
from datetime import datetime
from src.domain.log import Log

@dataclass
class Stats():
    """Statistics for the log entity."""

    avg_latency: float = 0.0
    p90: float = 0.0
    p95: float = 0.0
    p99: float = 0.0

    def _calculate_percentile(self, latencies: list[float], percentile: float) -> float:
        """Calculate the given percentile for the latencies."""
        if not latencies:
            return 0.0
        sorted_latencies = sorted(latencies)
        index = int(percentile / 100 * len(sorted_latencies))
        return sorted_latencies[index]

    def calculate_percentiles(self, latencies: list[float]) -> "Stats":
        """Calculate the percentiles for the given latencies."""
        p90 = self._calculate_percentile(latencies, 90)
        p95 = self._calculate_percentile(latencies, 95)
        p99 = self._calculate_percentile(latencies, 99)

        self.avg_latency = sum(latencies) / len(latencies) if latencies else 0.0
        self.p90 = p90
        self.p95 = p95
        self.p99 = p99

        return self

@dataclass(frozen=True)
class Domain:
    """Domain entity for the application."""
    id: int
    url: str
    stats: Stats
    logs: list[Log]
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    @property
    def latencies(self) -> list[float]:
        """Return the latencies for the domain."""
        latencies = []
        for log in self.logs:
            latencies.append(log.latency)
        return latencies
