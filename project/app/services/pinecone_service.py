from ..config import PINECONE_TOP_K
from ..clients import (
    client_pinecone_index
)
from .openai_service import embed_query
from ..models import Messages, Sessions, Users


async def query_pinecone(query: str, top_k: int = PINECONE_TOP_K) -> str:
    embedding_query = await embed_query(query)

    response = client_pinecone_index.query(
        vector=embedding_query,
        top_k=top_k,
        include_metadata=True,
        include_values=True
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


async def query_pinecone(query: str, top_k: int = PINECONE_TOP_K) -> str:
    embedding_query = await embed_query(query)

    response = client_pinecone_index.query(
        vector=embedding_query,
        top_k=top_k,
        include_metadata=True,
        include_values=True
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



async def store_user_message_embedding(
    user_id: str, 
    message_id: int, 
    embedding: list[float], 
    text: str, 
    session_id: str | None = None
):
    client_pinecone_index.upsert(
        vectors=[
            {
                "id": f"{user_id}:{message_id}",
                "values": embedding,
                "metadata": {
                    "user_id": user_id,
                    "message_id": message_id,
                    "session_id": session_id,
                    "text": text
                }
            }
        ]
    )
    

async def query_user_message_embeddings(user_id: str, embedding: list[float], top_k: int = PINECONE_TOP_K):
    result = client_pinecone_index.query(
        vector=embedding,
        top_k=top_k,
        filter={"user_id": {"$eq": user_id}},
        include_metadata=True
    )
    return result
