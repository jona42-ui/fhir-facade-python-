from fastapi import FastAPI
from fastapi.responses import RedirectResponse, Response
from app.api.patient import router as patient_router
from app.api.observation import router as observation_router
from app.api.capability import router as capability_router

app = FastAPI(title="FHIR Facade API", version="1.0.0")

@app.get("/", include_in_schema=False)
async def root():
    """Redirect root to API documentation."""
    return RedirectResponse(url="/docs")

@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    """Return empty response for favicon requests."""
    return Response(status_code=204)

@app.get("/api", include_in_schema=False)
async def api_redirect():
    """Redirect /api to documentation."""
    return RedirectResponse(url="/docs")

app.include_router(capability_router, tags=["Metadata"])
app.include_router(patient_router, prefix="/Patient", tags=["Patient"])
app.include_router(observation_router, prefix="/Observation", tags=["Observation"])
