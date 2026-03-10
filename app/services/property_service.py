from sqlalchemy.orm import Session
from app.repositories import property_repo

def create_property(db: Session, property_data):
    return property_repo.create_property(db, property_data)

def list_properties(db: Session):
    return property_repo.get_properties(db)