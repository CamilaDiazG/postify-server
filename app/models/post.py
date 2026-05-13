from datetime import datetime
import uuid
from typing import Optional

from sqlmodel import SQLModel, Field, Relationship

from app.models.user import User


class Post(SQLModel, table=True):
    __tablename__ = 'posts'

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    description: str
    user_id: uuid.UUID = Field(foreign_key="users.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    user: Optional[User] = Relationship(back_populates="posts")
