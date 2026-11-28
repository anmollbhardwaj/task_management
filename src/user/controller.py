from fastapi import HTTPException
from src.user.dtos import UserSchema
from sqlalchemy.orm import Session
from src.user.models import UserModel


def register(body:UserSchema,db:Session):
    # 1. Username Validation 
    #  2, Email Validation 
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_user:
        raise HTTPException(400, )
    return {"msg : Registration Done"}