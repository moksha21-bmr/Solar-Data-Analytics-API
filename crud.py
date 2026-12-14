from sqlalchemy.orm import Session
from models import SolarReading
from schemas import SolarReadingCreate
def create_reading(db: Session, reading: SolarReadingCreate):
    db_reading = SolarReading(reading_id=reading.reading_id,ts=reading.ts,inverter_id=reading.inverter_id,fn=reading.fn,addr=reading.addr,reg_count=reading.reg_count,regs=reading.regs,received_at=reading.received_at)
    db.add(db_reading)
    db.commit()
    db.refresh(db_reading)
    return db_reading
def get_readings(db: Session,skip: int = 0,limit: int = 10):
    return (db.query(SolarReading).offset(skip).limit(limit).all())
def get_reading(db: Session, reading_id: str):
    return (db.query(SolarReading).filter(SolarReading.reading_id == reading_id).first())