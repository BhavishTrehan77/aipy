from controllers.user_controller import(get_user_controller,create_user_controller,update_user_controller,delete_user_controller)
from fastapi import APIRouter
from schema.user_schema import UserSchema


router=APIRouter()

@router.post("/users")
def post_user(user:UserSchema):
    return create_user_controller(user)

@router.get("/users")
def find_user(sortBy:str,order:str,page:int=1,limit:int=10,name:str|None=None):
    return get_user_controller(sortBy,order,page,limit,name)

@router.patch("/users/{id}")
def updating_user(id:str,user:UserSchema):
    return update_user_controller(id,user)


@router.delete("/users/{id}")

def deleting_user(id:str):
    return delete_user_controller(id)