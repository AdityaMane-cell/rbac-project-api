from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

# this validates data sent by client to server during registration
class UserCreate(BaseModel):
    email: EmailStr
    username: str = Field(min_length=3, max_length=50, pattern=r"^[a-zA-Z0-9_]+$")
    password: str = Field(min_length=8, max_length=128)

# this validates data structure returned by server to the client after an operation(profile fetch or login)
class UserResponse(BaseModel):
    id: int
    email: EmailStr
    username: str
    role: str
    created_at: datetime

    # tells pydantic to read data from ORM objects (SQLalchemy model) by accessing attributes rather than expecting dictionary
    model_config = ConfigDict(from_attributes=True)