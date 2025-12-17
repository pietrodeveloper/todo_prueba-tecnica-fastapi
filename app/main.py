from fastapi import FastAPI

from app.core.handlers import unhandled_exception_handler
from app.core.logging import setup_logging
from app.core.middleware import audit_middleware
from app.routers import tasks, users, auth

setup_logging()

app = FastAPI()

app.middleware("http")(audit_middleware)
app.add_exception_handler(Exception, unhandled_exception_handler)

app.include_router(users.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
app.include_router(tasks.router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "ok"}