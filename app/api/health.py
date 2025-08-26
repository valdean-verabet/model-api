from fastapi import APIRouter

router = APIRouter()

@router.get("/health-check", tags=["Health"])
def health_check():
    return {"status": "ok"}
