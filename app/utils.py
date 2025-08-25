from typing import Dict, Any
from fastapi.responses import JSONResponse
from fastapi import HTTPException, status
import json

class FHIRJSONResponse(JSONResponse):
    """Custom JSON response for FHIR resources with proper content type."""
    
    def __init__(self, content: Any = None, status_code: int = 200, 
                 headers: Dict[str, str] = None, media_type: str = "application/fhir+json"):
        super().__init__(content=content, status_code=status_code, headers=headers, media_type=media_type)

def fhir_error_handler(error_msg: str, status_code: int = 404):
    """Create a FHIR-compliant error response."""
    from fhir.resources.operationoutcome import OperationOutcome
    
    outcome = OperationOutcome.model_construct(
        issue=[{
            "severity": "error",
            "code": "not-found" if status_code == 404 else "exception",
            "diagnostics": error_msg
        }]
    )
    return FHIRJSONResponse(
        content=outcome.model_dump(exclude_none=True),
        status_code=status_code
    )
