import typing
from fastapi import Depends, Request
from sqlalchemy.orm import Session

from .models import Messages, Sessions, Users
from .database import get_db
from .schema import QuestionBase
from .utils import get_or_create_session, get_or_create_user

async def get_user_by_mail(
    request_schema: Request, 
    db: Session = Depends(get_db)
) -> dict[typing.Any, Users, Session]:
    request_payload = await request_schema.json()
    # create and get user 
    user: Users = await get_or_create_user(email=request_payload.get("email"), db=db)
    # get the latest session id
    session = await get_or_create_session(user, db)
    return {
        "request_schema": request_payload, 
        "user": user, 
        "db": db,
        "session": session
    }

        
    