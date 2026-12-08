"""Application logic for the application."""

from src.domain.domain import Domain, Stats
from src.port.measurement_port import MeasurementPort
from src.port.domain_port import DomainPort

class DomainApp:
    """Application logic for the application."""

    def __init__(self, measurement_port: MeasurementPort, domain_port: DomainPort):
        self.measurement_port = measurement_port
        self.domain_port = domain_port

    def url(self, domain_id: int) -> str:
        """Return the URL for the domain."""
        url = self.domain_port.get_url(domain_id)
        return url

    def calculate_domain_stats(self, domain_id: int) -> Domain:
        """Get domain by id."""
        logs = self.measurement_port.get_logs(domain_id)
        latencies = [log.latency for log in logs]
        stats = Stats()

        return Domain(
            id=domain_id,
            url=self.url(domain_id),
            stats=stats.calculate_percentiles(latencies),
            logs=logs)
