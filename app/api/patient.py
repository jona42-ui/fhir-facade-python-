from typing import Dict, Any
from fastapi import APIRouter, status
from fastapi.responses import JSONResponse
from datetime import datetime
from fhir.resources.patient import Patient as FhirPatient
from sqlalchemy.orm import Session
from fastapi import Depends

from app.models.patient import Patient
from app.db.session import get_db
from app.utils import FHIRJSONResponse, fhir_error_handler

router = APIRouter()

@router.get("/{patient_id}", summary="Get Patient by ID", tags=["Patient"])
async def get_patient(patient_id: int, db: Session = Depends(get_db)):
    """Get a patient by ID."""
    db_patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not db_patient:
        return fhir_error_handler("Patient not found", status.HTTP_404_NOT_FOUND)
    
    fhir_patient = FhirPatient.model_construct(
        id=str(db_patient.id),
        name=[{"text": db_patient.name}] if db_patient.name else None
    )
    
    return FHIRJSONResponse(
        content=fhir_patient.model_dump(exclude_none=True),
        status_code=status.HTTP_200_OK
    )
