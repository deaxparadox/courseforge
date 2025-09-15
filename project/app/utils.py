import asyncio
import json
import os
from uuid import uuid4
from typing import Literal, Optional

from dotenv import load_dotenv
from openai import OpenAI
from pinecone import Pinecone, ServerlessSpec
from sqlalchemy import desc
from sqlalchemy.orm import Session
import tiktoken

from .config import HISTORY_QUERY_LIMIT, PINECONE_TOP_K
from .clients import (
    client_openrouter,
    client_embedding,
    client_pinecone,
    client_pinecone_index
)
from .models import Messages, Sessions, Users
from .services.openai_service import embed_query



async def check_for_id(_id: str, models: Literal['Sessions', "Users"], db: Session) -> bool:
    if models == 'Sessions':
        return db.query(Sessions).filter(Sessions.id == _id).first() is not None
    if models == 'Users':
        return db.query(Users).filter(Users.id == _id).first() is not None


async def generate_uuid_for(models: Literal['Sessions', "Users"], db: Session):
    while True:
        uid = str(uuid4())
        value = await check_for_id(uid, models, db)
        if value:
            asyncio.sleep(0.3)
            continue
        return uid


async def get_or_create_user(email: str, db: Sessions):
    user: Users = db.query(Users).filter_by(email=email).first()
    if not user:
        uid = await generate_uuid_for("Users", db)
        user = Users(email=email, id=uid)
        db.add(user)
        db.commit()
        db.refresh(user)
    return user


async def _create_session(user: Users, db: Session) -> Sessions:
    """
    Create a new session
    
    Args:
        user: `Users` models object
        db: `Session` object
        
    Returns:
        `Sessions` models object 
    """
    uid = await generate_uuid_for("Sessions", db)
    session = Sessions(user_id=user.id, id=uid)
    db.add(session)
    db.commit()
    db.refresh(session)
    return session



async def get_or_create_session(user: Users, db: Session, action: Optional[Literal['create']] = None) -> Sessions:
    """
    Create a new session
    
    Args:
        user: `Users` models object
        db: `Session` object
        action: if set to `"create"` then only new session is created, existing session is not queried, 
        
    Returns:
        `Sessions` models object 
    """
    if action == 'create':
        session = await _create_session(user, db)
    else:
        session = db.query(Sessions).filter_by(user_id=user.id).order_by(desc("created_at")).limit(1).first()
        if not session:
            session = await _create_session(user, db)
    return session


async def create_message(user_query: list, assistant_response: str) -> list[dict]:
    user_query.append({"assistant": assistant_response})
    return user_query

async def save_query_and_response(
    user_query: str, 
    assistant_response: str, 
    db: Session, 
    user: Users,
    session: Optional[Sessions] = None
):
    if not session:
        session = await get_or_create_session(user, db)
    message_dict = await create_message(user_query, assistant_response)
    # print("storing message:", message_dict)
    message = Messages(message=message_dict, user_id=user.id, session_id=session.id)
    db.add(message)
    db.commit()
    return message


async def get_history(user: Users, session: Sessions, db: Session):
    histories = db.query(Messages).filter_by(user_id=user.id, session_id=session.id).order_by(desc("created_at")).limit(HISTORY_QUERY_LIMIT).all()
    print("history len", len(histories))
    histories = [x.message for x in histories]
    last_histories = []
    for index, x in enumerate(reversed(histories)):
        print(index, type(x), len(x))
        for message in x:
            # print(type(message))
            if message.get("role") == "user" or message.get('role') == "assistant": 
                last_histories.append(message)
    return last_histories

