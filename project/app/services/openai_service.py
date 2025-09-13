from ..clients import (
    client_embedding,
)



async def embed_query(query: str):
    response = client_embedding.embeddings.create(
        model='text-embedding-3-large',
        input=query,
    )
    return response.data[0].embedding

generate_user_message_embedding = embed_query

