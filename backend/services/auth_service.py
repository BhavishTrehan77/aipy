from schema.auth_schema import SignupSchema,LoginSchema
from config.database import user_collection
from utils.hash import hash_password,verify_password
import jwt

def Signup(user:SignupSchema):
    user=user.model_dump()
    if(user["password"]):
        user["password"]=hash_password(user["password"])
    user=user_collection.insert_one(user)
    return user.inserted_id



def Login(email:str,password:str):
    user=user_collection.find_one({"email":email})
    if not user:
        return None
    isMatch=verify_password(password,user["password"])
    if not isMatch:
        return None
    token=jwt.encode({"user_id":str(user["_id"]),"email":user["email"]},"accseckey",algorithm="HS256")
    return { "access_token": token,
    "user": user}
    