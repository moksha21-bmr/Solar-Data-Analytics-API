from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from models import SolarReading
from schemas import SolarReadingCreate, SolarReadingResponse
from crud import create_reading, get_readings, get_reading
from analytics import (get_total_readings,get_inverter_summary,get_readings_by_date,get_inverter_analytics,get_register_quality,get_duplicate_readings,get_readings_by_hour,get_missing_data,get_ingestion_delay,get_inverter_comparison)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Solar Data Analytics API",description="API for solar inverter readings and analytics")

@app.get("/")
def home():
    return {"message": "Solar Data Analytics API is running"}

@app.post("/readings",response_model=SolarReadingResponse)
def add_reading(reading: SolarReadingCreate,db: Session = Depends(get_db)):
    return create_reading(db, reading)
@app.get("/readings",response_model=list[SolarReadingResponse])
def read_readings(skip: int = 0,limit: int = 10,db: Session = Depends(get_db)):
    return get_readings(db, skip, limit)

@app.get("/readings/{reading_id}",response_model=SolarReadingResponse)
def read_single_reading(reading_id: str,db: Session = Depends(get_db)):
    reading = get_reading(db, reading_id)
    if reading is None:
        raise HTTPException(status_code=404,detail="Reading not found")
    return reading

@app.get("/analytics/readings/count")
def total_readings(db: Session = Depends(get_db)):
    return get_total_readings(db)

@app.get("/analytics/inverters")
def inverter_summary(db: Session = Depends(get_db)):
    return get_inverter_summary(db)

@app.get("/analytics/readings/by-date")
def readings_by_date(db: Session = Depends(get_db)):
    return get_readings_by_date(db)

@app.get("/analytics/inverters/comparison")
def inverter_comparison(db: Session = Depends(get_db)):
    return get_inverter_comparison(db)

@app.get("/analytics/inverters/{inverter_id}")
def inverter_analytics(inverter_id: int,db: Session = Depends(get_db)):
    return get_inverter_analytics(db, inverter_id)

@app.get("/analytics/data-quality/registers")
def register_quality(db: Session = Depends(get_db)):
    return get_register_quality(db)

@app.get("/analytics/data-quality/duplicates")
def duplicate_readings(db: Session = Depends(get_db)):
    return get_duplicate_readings(db)

@app.get("/analytics/readings/by-hour")
def readings_by_hour(db: Session = Depends(get_db)):
    return get_readings_by_hour(db)

@app.get("/analytics/data-quality/missing")
def missing_data(db: Session = Depends(get_db)):
    return get_missing_data(db)

@app.get("/analytics/ingestion-delay")
def ingestion_delay(db: Session = Depends(get_db)):
    return get_ingestion_delay(db)
