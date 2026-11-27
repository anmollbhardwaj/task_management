from sqlalchemy import Column, String, Integer, DateTime, Boolean 
from src.utils.db import Base

class UserModel(Base):
    __tablename__ = "user_table"

    id = Column(Integer, primary_key = True )
    name  = Column(String)
    username = Column(Stiring, nullable=False)
    hash_password = Column(String, nullable=False)
    email = Column(String)
    # mobile_number = Column(Integer)

    




     