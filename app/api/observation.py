from typing import Dict, Any
from fastapi import APIRouter, status
from fastapi.responses import JSONResponse
from datetime import datetime
from fhir.resources.observation import Observation as FhirObservation
from sqlalchemy.orm import Session
from fastapi import Depends

from app.models.observation import Observation
from app.db.session import get_db
from app.utils import FHIRJSONResponse, fhir_error_handler

router = APIRouter()

@router.get("/{observation_id}", summary="Get Observation by ID", tags=["Observation"])
async def get_observation(observation_id: int, db: Session = Depends(get_db)):
    """Get an observation by ID."""
    db_observation = db.query(Observation).filter(Observation.id == observation_id).first()
    if not db_observation:
        return fhir_error_handler("Observation not found", status.HTTP_404_NOT_FOUND)
    
    fhir_observation = FhirObservation.model_construct(
        id=str(db_observation.id),
        valueString=db_observation.value,
        status="final"
    )
    
    return FHIRJSONResponse(
        content=fhir_observation.model_dump(exclude_none=True),
        status_code=status.HTTP_200_OK
    )
