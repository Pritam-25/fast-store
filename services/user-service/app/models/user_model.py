from sqlmodel import SQLModel, Field
from pydantic import EmailStr
from typing import Optional
import uuid


class User(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True, nullable=False)
    username: Optional[str]
    email: EmailStr = Field(unique=True, index=True, nullable=False)
    password: str
