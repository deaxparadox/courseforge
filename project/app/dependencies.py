import typing
from fastapi import Depends, Request
from sqlalchemy.orm import Session

from .models import Messages, Sessions, Users
from .database import get_db
from .schema import QuestionBase

async def get_user_by_mail(
    request_schema: Request, 
    db: Session = Depends(get_db)
) -> dict[typing.Any, Users, Session]:
    request_payload = await request_schema.json()
    user: Users = db.query(Users).filter_by(email=request_payload.get("email")).first()
    if not user:
        user = Users(email=request_payload.get("email"))
        db.add(user)
        db.commit()
        db.refresh(user)
    return {"request_schema": request_payload, "user": user, "db": db}
        
    