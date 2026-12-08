"""adapter for client"""

from src.infra.globalping.map import log_map
from src.domain.log import Log
from src.port.measurement_port import MeasurementPort
from src.infra.globalping.client import GlobalPingClient


class GlobalPingAdapter(MeasurementPort):
    """Send request and translate api log to domain log obj"""
    def __init__(self, client: GlobalPingClient):
        self.client = client

    def measure_domain(self, domain: str, country: str) -> list[Log]:
        measurement_id = self.client.create_measurement(domain, country)
        logs = self.client.fetch_results(measurement_id)

        return [log_map(log) for log in logs]
