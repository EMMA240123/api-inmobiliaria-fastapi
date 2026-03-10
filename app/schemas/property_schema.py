from pydantic import BaseModel

class PropertyCreate(BaseModel):
    address: str
    rooms: int
    price: float

class PropertyResponse(PropertyCreate):
    id: int

    class Config:
        orm_mode = True