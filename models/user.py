from database import Base
from sqlalchemy import Column, Integer, String, TIMESTAMP, func


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(255))
    age = Column(Integer)
    email = Column(String(255), unique=True)
    createdAt = Column(TIMESTAMP, nullable=False, server_default=func.now())
