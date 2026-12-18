from fastapi import APIRouter
from controllers.auth_controller import(SignupController,LoginController,frogotController,resetController)
from schema.auth_schema import(SignupSchema,LoginSchema)

router=APIRouter()

@router.post("/signup")
def Signup_router(signup:SignupSchema):
    return SignupController(signup)


@router.post("/login")
def Login_router(email:str,password:str):
    return LoginController(email,password)

@router.post("/forgot")
def forgot_router(email:str):
    return frogotController(email)

@router.post("/reset/{token}")
def reset_router(token:str,password:str):
    return resetController(token,password)

