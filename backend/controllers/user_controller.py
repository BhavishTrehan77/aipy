from services.user_service import(create_user,get_user,patchUser,deleteUser)
from schema.user_schema import UserSchema




def create_user_controller(user:UserSchema):
    return create_user(user)

def get_user_controller():
    return get_user()


def update_user_controller(id:str,user:UserSchema):
    return patchUser(id,user)

def delete_user_controller(id:str):
    return deleteUser(id)


