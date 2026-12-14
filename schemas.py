from datetime import datetime
from pydantic import BaseModel
class SolarReadingCreate(BaseModel):
    reading_id: str
    ts: datetime
    inverter_id: int
    fn: int
    addr: int
    reg_count: int
    regs: list[int]
    received_at: datetime
class SolarReadingResponse(SolarReadingCreate):
    id: int
    class Config:
        from_attributes = True