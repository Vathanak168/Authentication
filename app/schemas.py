from typing import Optional
from pydantic import BaseModel

class UserBase(BaseModel):
    username: str
class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    is_admin: bool = False

    class Config:
        from_attributes = True  # Allows Pydantic to read SQLAlchemy models natively
        
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None
