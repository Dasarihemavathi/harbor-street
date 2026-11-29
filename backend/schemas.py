from pydantic import BaseModel, EmailStr, Field


class MessageIn(BaseModel):
    name: str =Field(min_length=1, max_length=100)
    email:EmailStr
    message: str= Field(min_length=1, max_length=2000)
    website:str = ""
    