"""Example where the public API deliberately accepts URLs as strings."""


class EndpointConfig:
    def __init__(self, base_url: str) -> None:
        """Keep the string API for compatibility; parsing happens downstream."""
        self.base_url = base_url
