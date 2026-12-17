from schema.auth_schema import SignupSchema,LoginSchema
from config.database import user_collection
from utils.hash import hash_password,verify_password
import jwt
import secrets
from datetime import datetime,timedelta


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

def forgot(email:str):
    user=user_collection.find_one({"email":email})
    if not user:
        return None
    token=secrets.token_urlsafe(32)
    expires=datetime.utcnow() +timedelta(minutes=15)
    new=user_collection.update_one({"_id":user["_id"]},{"$set":{"resetPasswordToken":token,"resetPasswordExpire":expires}})
    return{
        "message":"Password Reset token generated",
        "token":token
    }

def reset(token:str,password:str):
    user=user_collection.find_one({
        "resetPasswordToken":token
    })
    if not user:
        return None
    if user["resetPasswordExpire"]<datetime.utcnow():
        return None
    hashed_password=hash_password(password)
    user_collection.update_one({"_id":user["_id"]},{"$set":{"password":hashed_password},"$unset":{"resetPasswordToken": "",
                "resetPasswordExpire": ""}})
    return{
        "message":"Password Reset Successfully done"
    }