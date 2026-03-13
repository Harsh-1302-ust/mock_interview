import os
from dotenv import load_dotenv

load_dotenv()

def get_env(key: str):
    value = os.getenv(key)
    if not value:
        raise ValueError(f"{key} not set in environment")
    return value


import os
from dotenv import load_dotenv

load_dotenv()

AZURE_OPENAI_ENDPOINT_EUS2 = os.getenv("AZURE_OPENAI_ENDPOINT_EUS2")
AZURE_OPENAI_APIKEY_EUS2 = os.getenv("AZURE_OPENAI_APIKEY_EUS2")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")

MODEL_NAME = os.getenv("MODEL_NAME")