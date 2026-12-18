from fastapi import FastAPI
from routes.user_route import router as user_router
from routes.auth_route import router as auth_router
from routes.file_routes import router as file_router
from routes.ai_routes import router as ai_router
app=FastAPI()



app.include_router(user_router,prefix="/api/v1")
app.include_router(auth_router,prefix="/api/auth")
app.include_router(file_router,prefix="/api/file")
app.include_router(ai_router,prefix="/api/ai")