from pydantic import BaseModel

class SignupSchema(BaseModel):
    name: str
    email: str
    password: str
    confirm_password: str

class LoginSchema(BaseModel):
    email: str
    password: str
