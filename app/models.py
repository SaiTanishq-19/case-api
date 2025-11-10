from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

# ✅ Patient Table
class Patient(SQLModel, table=True):
    __tablename__ = "patients"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    age: Optional[int] = None
    gender: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


# ✅ Visit Table
class Visit(SQLModel, table=True):
    __tablename__ = "visits"

    id: Optional[int] = Field(default=None, primary_key=True)
    patient_id: int = Field(foreign_key="patients.id")
    visit_date: datetime = Field(default_factory=datetime.utcnow)
    reason: Optional[str] = None
    doctor_name: Optional[str] = None


# ✅ Case Field Definitions
class CaseField(SQLModel, table=True):
    __tablename__ = "case_fields"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    field_type: str
    category: Optional[str] = None


# ✅ Case Observations
class CaseObservation(SQLModel, table=True):
    __tablename__ = "case_observations"

    id: Optional[int] = Field(default=None, primary_key=True)
    visit_id: int = Field(foreign_key="visits.id")
    field_id: int = Field(foreign_key="case_fields.id")
    value: str


# ✅ Diagnosis
class Diagnosis(SQLModel, table=True):
    __tablename__ = "diagnoses"

    id: Optional[int] = Field(default=None, primary_key=True)
    visit_id: int = Field(foreign_key="visits.id")
    diagnosis_name: str
    notes: Optional[str] = None


# ✅ Prescription
class Prescription(SQLModel, table=True):
    __tablename__ = "prescriptions"

    id: Optional[int] = Field(default=None, primary_key=True)
    visit_id: int = Field(foreign_key="visits.id")
    medicine_name: str
    dosage: Optional[str] = None
    frequency: Optional[str] = None
    duration: Optional[str] = None
