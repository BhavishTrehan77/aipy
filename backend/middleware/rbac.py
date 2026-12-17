from fastapi import HTTPException, Depends
from middleware.auth_middleware import auth_middleware
def RBAC(user=Depends(auth_middleware)):
    if user["role"]!="admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )
    return user
