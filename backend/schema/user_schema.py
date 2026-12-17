from pydantic import BaseModel,EmailStr,Field

class UserSchema(BaseModel):
    name: str = Field(min_length=2,max_length=50)
    email: EmailStr
    password: str


