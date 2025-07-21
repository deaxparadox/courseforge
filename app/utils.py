import os

from dotenv import load_dotenv
from openai import OpenAI
from pinecone import Pinecone, ServerlessSpec

from .clients import (
    client_openrouter,
    client_embedding,
    client_pinecone,
    client_pinecone_index
)


def get_gpt_response(prompt_template: str, placeholders: dict) -> str:
    prompt = prompt_template.format(**placeholders)
    response = client_openrouter.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "system", "content": prompt}],
    )
    return response.choices[0].message.content 




def embed_query(query: str):
    response = client_embedding.embeddings.create(
        model='text-embedding-3-large',
        input=query,
    )
    return response.data[0].embedding


def query_pinecone(query: str, top_k=5) -> str:
    embedding_query = embed_query(query)

    response = client_pinecone_index.query(
        vector=embedding_query,
        top_k=top_k,
        include_metadata=True
    )

    results = []
    for match in response["matches"]:
        results.append({
            "id": match['id'],
            "score": match['score'],
            "text": match["metadata"]['text']
        })

    full_text_list = [x['text'] for x in results]
    full_text = "\n".join(full_text_list)

    return full_text