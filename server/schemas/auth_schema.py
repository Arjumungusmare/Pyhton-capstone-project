
from pydantic import BaseModel, EmailStr, Field


class SignupSchema(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=8)
    confirm_password: str


class LoginSchema(BaseModel):
    email: EmailStr
    password: str
