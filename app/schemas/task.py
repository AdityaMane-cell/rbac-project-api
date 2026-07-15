from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

# user sends valid schema for creating a new task (what client must send)
class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str | None = Field(default=None, max_length=2000)

# user sends valid schema for updating a existing task(what client can change)
class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = Field(default=None, max_length=2000)
    completed: bool | None = None

# server sends valid schema to user's GET request(hides internal data if necessary)
class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool
    owner_id: int
    created_at: datetime
    update_at: datetime

    model_config = ConfigDict(from_attributes=True)