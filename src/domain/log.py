"""Log entity for the application."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Log:
    """Log entity for the application."""
    id : int
    method: str
    latency: float
    timestamp: datetime = datetime.now()

@dataclass
class Stats():
    """Statistics for the log entity."""

    avg_latency: float
    p90: float
    p95: float
    p99: float

    def _calculate_percentile(self, latencies: list[float], percentile: float) -> float:
        """Calculate the given percentile for the latencies."""
        if not latencies:
            return 0.0
        sorted_latencies = sorted(latencies)
        index = int(percentile / 100 * len(sorted_latencies))
        return sorted_latencies[index]

    def calculate_percentiles(self, latencies: list[float]) -> None:
        """Calculate the percentiles for the given latencies."""
        self.p90 = self._calculate_percentile(latencies, 90)
        self.p95 = self._calculate_percentile(latencies, 95)
        self.p99 = self._calculate_percentile(latencies, 99)

        return Stats(avg_latency=sum(latencies)/len(latencies) if latencies else 0.0,
                     p90=self.p90, p95=self.p95, p99=self.p99)

@dataclass(frozen=True)
class Domain:
    """Domain entity for the application."""
    id: int
    url: str
    stats: Stats
    logs: list[Log]
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

    @property
    def latencies(self) -> list[float]:
        """Return the latencies for the domain."""
        latencies = []
        for log in self.logs:
            latencies.append(log.latency)
        return latencies
