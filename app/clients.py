import os

from openai import OpenAI
from pinecone import Pinecone

from . import config


client_openrouter = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=config.OPENROUTER_API_KEY)
client_embedding = OpenAI(api_key=config.OPENAI_API_KEY)
client_pinecone = Pinecone(api_key=config.PINECONE_API_KEY)


def get_pinecone_index():
    return os.getenv("INDEX_NAME")


def init_pinecone() -> Pinecone.Index:
    pinecone_index_name = get_pinecone_index()
    indexes = client_pinecone.list_indexes()
    if pinecone_index_name not in [x['name'] for x in indexes]:
        raise RuntimeError("Pinecone index not found")
    index = client_pinecone.Index(pinecone_index_name)
    return index

client_pinecone_index: Pinecone.Index = init_pinecone()