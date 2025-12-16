from fastapi import FastAPI

from app.routers import users, auth

app = FastAPI()

app.include_router(users.router, prefix="/api")
app.include_router(auth.router, prefix="/api")