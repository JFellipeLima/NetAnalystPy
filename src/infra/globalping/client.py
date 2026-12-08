"""Client for Globalping API."""

import time
import requests
from src.configs.envfile import  BASE_URL, TOKEN


class GlobalPingClient():
    """Client for interacting with the Globalping API."""

    def __init__(self):
        self.session = requests.Session()

        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
        })

        self.session.headers["Authorization"] = f"Bearer {TOKEN}"

    def create_measurement(self, domain: str, country: str) -> str:
        """Create a measurement for the given URL."""
        body = {
            "type": "http",
            "target": domain ,
            "locations": [
                {"country": country},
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

    def _get_measurement(self, measurement_id: str) -> requests.Response:
        """Get the measurement results for the given measurement ID."""
        return self.session.get(
            f"{BASE_URL}/measurements/{measurement_id}",
            timeout=30,
        )

    def fetch_results(self, measurement_id: str) -> list:
        """fetch and return logs"""
        response = self._get_measurement(measurement_id)
        response.raise_for_status()
        data = response.json()
        c=0

        while data["status"] == "in-progress" and c < 10:
            c+=1

            time.sleep(1)
            response = self._get_measurement(measurement_id)
            response.raise_for_status()
            data = response.json()

        if data["status"] == "failed":
            raise RuntimeError("Globalping measurement failed")

        if data["status"] != "finished":
            raise TimeoutError("Measurement did not finish in time")

        results = data["results"]

        logs = []
        for result in results:
            log = {
                    "method": data["type"],
                    "latency": result["result"]["timings"]["total"],
                    "location": f'{result["probe"]["city"]}, {result["probe"]["country"]}',
                    "created_at": data["createdAt"]
                    }
            logs.append(log)

        return logs
