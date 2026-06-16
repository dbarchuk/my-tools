from datetime import datetime

from pydantic import BaseModel


class NoteCreate(BaseModel):
    content: str
    is_public: bool = False


class NoteUpdate(BaseModel):
    content: str | None = None
    is_public: bool | None = None


class NoteResponse(BaseModel):
    id: str
    created_by_id: str
    content: str
    is_public: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
