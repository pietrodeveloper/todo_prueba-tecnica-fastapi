from fastapi import FastAPI

from app.routers import tasks, users, auth

app = FastAPI()

app.include_router(users.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
app.include_router(tasks.router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "ok"}