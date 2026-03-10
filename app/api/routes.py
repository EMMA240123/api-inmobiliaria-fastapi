from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.property_schema import PropertyCreate, PropertyResponse
from app.services import property_service
from app.core.database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/properties", response_model=PropertyResponse)
def create_property(property: PropertyCreate, db: Session = Depends(get_db)):
    return property_service.create_property(db, property)

@router.get("/properties", response_model=list[PropertyResponse])
def list_properties(db: Session = Depends(get_db)):
    return property_service.list_properties(db)