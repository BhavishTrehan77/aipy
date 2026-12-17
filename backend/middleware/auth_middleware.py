import jwt
from fastapi import HTTPException,Request,Response,NextF


def auth_middleware(req:Request):
    authHeader=req.headers.get("authorization")
    if not authHeader:
        raise HTTPException(
            status_code=401,
            detail="Authorization header missing"
        )
    token=authHeader.split(" ")[1]
    decode=jwt.decode(token,"accseckey",algorithms=["HS256"])
    return decode
