from schema.user_schema import UserSchema
from config.database import user_collection
from bson import ObjectId


def create_user(user:UserSchema):
    user=user_collection.insert_one(user.model_dump())
    return str(user.inserted_id)


def get_user(sort_by:str,order:str,page:int,limit:int,name:str):
    skip=(page-1)*limit
    order_value=1 if order=="asc" else -1
    filter={}
    if(name):
        filter["name"]=name
    user=user_collection.find(filter).sort(sort_by,order_value).skip(skip).limit(limit)
    return list(user)

def get_user_by_id(id:str):
    user=user_collection.find_one({"_id":ObjectId(id)})
    return user

def patchUser(id:str,user:UserSchema):
    user=user_collection.update_one({"_id":ObjectId(id)},{"$set":user.model_dump(exclude_unset=True)})
    return user.modified_count

def deleteUser(id:str):
    user=user_collection.delete_one({"_id":ObjectId(id)})
    return user.deleted_count