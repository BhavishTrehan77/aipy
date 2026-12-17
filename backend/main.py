from fastapi import FastAPI
from routes.user_route import router as user_router
from routes.auth_route import router as auth_router

app=FastAPI()



app.include_router(user_router,prefix="/api/v1")
app.include_router(auth_router,prefix="/api/auth")