from sqlalchemy import Column, Integer, String, Float
from app.core.database import Base

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    address = Column(String(255))
    rooms = Column(Integer)
    price = Column(Float)