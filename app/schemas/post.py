from datetime import datetime
from sqlmodel import SQLModel, Field
import uuid

class PostCreate(SQLModel):
    description: str
    user_id: uuid.UUID

class PostRead(SQLModel):
    id: uuid.UUID
    user_id: uuid.UUID
    description: str
    created_at: datetime

class PostUpdate(SQLModel):
    description: str

class PostDelete(SQLModel):
    id: uuid.UUID