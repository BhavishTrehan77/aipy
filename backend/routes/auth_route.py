from fastapi import APIRouter
from controllers.auth_controller import(SignupController,LoginController)
from schema.auth_schema import(SignupSchema,LoginSchema)

router=APIRouter()

@router.post("/signup")
def Signup_router(signup:SignupSchema):
    return SignupController(signup)


@router.post("/login")
def Login_router(email:str,password:str):
    return LoginController(email,password)

