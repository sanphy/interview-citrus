# schemas.py
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    name: str
    age: int
    email: EmailStr

class UserOut(UserCreate):
    id: int

    class Config:
        orm_mode = True
