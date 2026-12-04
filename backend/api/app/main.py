from fastapi import FastAPI
from app.routers import auth, health, users

app = FastAPI(
    title="FinFlow API",
    description="FinFlow Growth Experimentation Platform",
    version="0.1.0"
)

app.include_router(health.router)
app.include_router(users.router)
app.include_router(auth.router)