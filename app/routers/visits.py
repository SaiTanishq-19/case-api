from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from pydantic import BaseModel
from ..models import Patient, Visit
from ..deps import db_session_dep

router = APIRouter(prefix="/visit", tags=["visit"])

class StartVisit(BaseModel):
    patient_name: str
    reason: str | None = None

@router.post("/start", response_model=Visit)
def start_visit(payload: StartVisit, session: Session = Depends(db_session_dep)):
    # Create a new patient for now
    patient = Patient(name=payload.patient_name)
    session.add(patient)
    session.flush()

    visit = Visit(patient_id=patient.id, reason=payload.reason)
    session.add(visit)
    session.commit()
    session.refresh(visit)
    return visit

@router.get("/{visit_id}", response_model=Visit)
def get_visit(visit_id: int, session: Session = Depends(db_session_dep)):
    visit = session.get(Visit, visit_id)
    if not visit:
        raise HTTPException(status_code=404, detail="Visit not found")
    return visit
