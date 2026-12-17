from pydantic import BaseModel,Field,EmailStr


class forgot(BaseModel):
    email:EmailStr

class ResetPasswordSchema(BaseModel):
    token:str
    password: str=Field(min_length=8)
