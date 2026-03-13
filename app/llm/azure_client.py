from openai import AsyncAzureOpenAI

from app.config.settings import (
    AZURE_OPENAI_APIKEY_EUS2,
    AZURE_OPENAI_ENDPOINT_EUS2,
    AZURE_OPENAI_API_VERSION
)

client = AsyncAzureOpenAI(
    api_key=AZURE_OPENAI_APIKEY_EUS2,
    azure_endpoint=AZURE_OPENAI_ENDPOINT_EUS2,
    api_version=AZURE_OPENAI_API_VERSION
)