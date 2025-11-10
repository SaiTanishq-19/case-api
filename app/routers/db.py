from sqlmodel import SQLModel, create_engine
from .config import settings


def get_engine():
    engine = create_engine(
        settings.DATABASE_URL,
        echo=settings.ECHO_SQL
    )
    return engine


engine = get_engine()


def init_db():
    # ✅ Import all models so they get registered
    from .models import (
        Patient, Visit, CaseField,
        CaseObservation, Diagnosis, Prescription
    )

    # ✅ Create all tables in Supabase
    SQLModel.metadata.create_all(engine)
