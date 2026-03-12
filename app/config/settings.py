import os
from dotenv import load_dotenv

load_dotenv()

def get_env(key: str):
    value = os.getenv(key)
    if not value:
        raise ValueError(f"{key} not set in environment")
    return value


AZURE_OPENAI_ENDPOINT = get_env("AZURE_OPENAI_ENDPOINT_EUS2")
AZURE_OPENAI_API_KEY = get_env("AZURE_OPENAI_APIKEY_EUS2")
AZURE_OPENAI_API_VERSION = get_env("AZURE_OPENAI_API_VERSION")
MODEL_NAME = get_env("MODEL_NAME")