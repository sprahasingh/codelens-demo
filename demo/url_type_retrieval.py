"""Minimal URL typing example for the CodeLens retrieval demo."""


class EndpointConfig:
    def __init__(self, base_url: str = None) -> None:
        self.base_url = base_url
