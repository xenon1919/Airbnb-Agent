import os

BASE_URL = os.environ.get("BASE_URL", "http://localhost:8000/v1")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "abc-123")

def set_from_env(base_url: str = None, api_key: str = None):
    if base_url:
        os.environ["BASE_URL"] = base_url
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
