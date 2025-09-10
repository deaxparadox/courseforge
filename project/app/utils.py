import os

from dotenv import load_dotenv
from openai import OpenAI
from pinecone import Pinecone, ServerlessSpec
from sqlalchemy.orm import Session

from .clients import (
    client_openrouter,
    client_embedding,
    client_pinecone,
    client_pinecone_index
)
from .models import Messages, Users


def get_gpt_response(
    *, 
    prompt_template: str | None = None, 
    placeholders: dict | None = None, 
    question: str | None = None,
    system_prompt: str | None = None
) -> tuple[str, str]:
    if prompt_template and placeholders:
        prompt = prompt_template.format(**placeholders)
        messages = [{"role": "system", "content": prompt}]
    if question:
        if system_prompt:
            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ]    
        else:
            messages = [{"role": "user", "content": question}]    
        
    response = client_openrouter.chat.completions.create(
        model="gpt-4",
        messages=messages
    )
    return messages, response.choices[0].message.content 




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


def save_query_and_response(user_query: str, assistant_response: str, db: Session, user: Users):
    message_dict = {
        "user": user_query,
        "assistant": assistant_response
    }
    message = Messages(message=message_dict, user_id=user.id)
    db.add(message)
    db.commit()
    return message