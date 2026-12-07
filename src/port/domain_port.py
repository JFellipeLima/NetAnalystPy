"""Domain port for the application."""

class DomainPort:
    """Domain port for the application."""

    def get_url(self, domain_id: int) -> str:
        """Get the URL for the domain."""
        raise NotImplementedError
