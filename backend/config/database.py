from pymongo import MongoClient

MONGO_URL="mongodb+srv://beatHubUser:<db_password>@beathubuser.yi1fp0a.mongodb.net/pythonn-ai"

client=MongoClient(MONGO_URL)


db=client["Bhavish_db"]

user_collection=db["users"]