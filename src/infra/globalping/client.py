"""Client for Globalping API."""

import requests
from src.configs.envfile import  BASE_URL, TOKEN
from src.infra.globalping.map import log_map

class GlobalPingClient():
    """Client for interacting with the Globalping API."""

    def __init__(self):
        self.session = requests.Session()

        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
        })

        self.session.headers["Authorization"] = f"Bearer {TOKEN}"

    def _create_session(self, domain: str) -> str:
        """Create a ping measurement for the given URL."""
        body = {
            "type": "http",
            "target": domain ,
            "locations": [
                {"country": "BR"},
                {"country": "PL"},
            ]
        }

        response = self.session.post(
            f"{BASE_URL}/measurements",
            json=body,
            timeout=15
        )

        response.raise_for_status()
        data = response.json()
        return data["id"]

    def get_logs(self, domain: str) -> list:
        """Get the measurement results for the given measurement ID."""
        domain_id = self._create_session(domain)
        response = self.session.get(
            f"{BASE_URL}/measurements/{domain_id}",
            timeout=30,
        )

        response.raise_for_status()
        data = response.json()
        logs = []
        for i in data["results"]:
            log = {
                    "method": data["type"],
                    "latency": i["result"]["timings"]["total"]
                    }
            logs.append(log_map(log))

        return logs
