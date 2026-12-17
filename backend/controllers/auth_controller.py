from services.auth_service import Signup,Login
from schema.auth_schema import(SignupSchema,LoginSchema)

def SignupController(data:SignupSchema):
    return Signup(data)


def LoginController(email:str,password:str):
    return Login(email,password)


