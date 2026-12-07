"""Logs port for the application."""

from src.domain.log import Log

class LogPort:
    """Log port for the application."""

    def get_logs(self, domain_id: int) -> list[Log]:
        """Get logs for the given domain."""
        raise NotImplementedError
