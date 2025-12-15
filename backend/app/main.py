from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import tasks, auth
from app.database import init_db
from app.models.user import User
from app.models.task import Task
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(lifespan=lifespan)

# CORS is CRITICAL for Frontend (3000) -> Backend (8000)
# Allowing all for now to ensure it works, but can be restricted for prod.
origins = [
    "http://localhost:3000",
    "http://localhost",
    "http://nuxty_frontend:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tasks.router)
app.include_router(auth.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
