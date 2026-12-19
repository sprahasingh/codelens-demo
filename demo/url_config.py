"""Small URL configuration example for the CodeLens retrieval demo."""


class ServiceClient:
    def __init__(self, base_url: str = None):
        self.base_url = base_url
