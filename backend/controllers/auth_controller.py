from services.auth_service import (Signup,Login,forgot,reset)
from schema.auth_schema import(SignupSchema,LoginSchema)

def SignupController(data:SignupSchema):
    return Signup(data)


def LoginController(email:str,password:str):
    return Login(email,password)

def frogotController(email:str):
    return forgot(email)

def resetController(token:str,password:str):
    return reset(token,password)



