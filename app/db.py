from sqlmodel import SQLModel, create_engine, Session
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./case.db"
    ECHO_SQL: bool = False

    class Config:
        env_file = ".env"

@lru_cache
def get_settings():
    return Settings()

def get_engine():
    settings = get_settings()
    connect_args = {}
    if settings.DATABASE_URL.startswith("sqlite"):
        connect_args = {"check_same_thread": False}
    engine = create_engine(
        settings.DATABASE_URL,
        echo=settings.ECHO_SQL,
        connect_args=connect_args
    )
    return engine

engine = get_engine()

def get_session():
    with Session(engine) as session:
        yield session

def init_db():
    from .models import Patient, Visit
    SQLModel.metadata.create_all(engine)
