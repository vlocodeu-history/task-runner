import os
from sqlmodel import create_engine, Session, SQLModel

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    # Fallback or error, for docker-compose it's fine but for safety:
    print("WARNING: DATABASE_URL not set, using default sqlite for testing")
    DATABASE_URL = "sqlite:///./test.db"

# connect_args={"check_same_thread": False} is for sqlite
connect_args = {}
if "sqlite" in DATABASE_URL:
    connect_args = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, echo=True, connect_args=connect_args)

def init_db():
    SQLModel.metadata.create_all(engine)

def get_db():
    with Session(engine) as session:
        yield session
