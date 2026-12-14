from sqlalchemy import func
from sqlalchemy.orm import Session
from models import SolarReading
def get_total_readings(db: Session):
    total = db.query(func.count(SolarReading.id)).scalar()
    return {"total_readings": total}
def get_inverter_summary(db: Session):
    results = (db.query(SolarReading.inverter_id,func.count(SolarReading.id).label("total_readings"),func.min(SolarReading.ts).label("first_reading"),func.max(SolarReading.ts).label("last_reading")).group_by(SolarReading.inverter_id).all())
    return [{"inverter_id": row.inverter_id,"total_readings": row.total_readings,"first_reading": row.first_reading,"last_reading": row.last_reading} for row in results]

def get_readings_by_date(db: Session):
    results = (db.query(func.date(SolarReading.ts).label("date"),func.count(SolarReading.id).label("total_readings")).group_by(func.date(SolarReading.ts)).order_by(func.date(SolarReading.ts)).all())
    return [{"date": row.date,"total_readings": row.total_readings}for row in results]

def get_inverter_analytics(db: Session, inverter_id: int):
    result = (db.query(func.count(SolarReading.id).label("total_readings"),func.min(SolarReading.ts).label("first_reading"),func.max(SolarReading.ts).label("last_reading")).filter(SolarReading.inverter_id == inverter_id).first())
    return {"inverter_id": inverter_id,"total_readings": result.total_readings,"first_reading": result.first_reading,"last_reading": result.last_reading}

def get_register_quality(db: Session):
    readings = db.query(SolarReading).all()
    total_records = len(readings)
    valid_records = 0
    invalid_records = 0
    for reading in readings:
        if reading.regs is not None and len(reading.regs) == reading.reg_count:
            valid_records += 1
        else:
            invalid_records += 1
    return {"total_records": total_records,"valid_records": valid_records,"invalid_records": invalid_records}

def get_duplicate_readings(db: Session):
    result = (db.query(SolarReading.reading_id,func.count(SolarReading.id).label("count")).group_by(SolarReading.reading_id).having(func.count(SolarReading.id) > 1).all())
    return {"duplicate_reading_ids": len(result),"duplicates": [{"reading_id": row.reading_id,"count": row.count}for row in result]}

def get_readings_by_hour(db: Session):
    results = (db.query(func.extract("hour", SolarReading.ts).label("hour"),func.count(SolarReading.id).label("total_readings")).group_by(func.extract("hour", SolarReading.ts)).order_by(func.extract("hour", SolarReading.ts)).all())
    return [{"hour": int(row.hour),"total_readings": row.total_readings}for row in results]

def get_missing_data(db: Session):
    result = db.query(func.count(SolarReading.id).label("total_records"),func.count(SolarReading.reading_id).label("reading_id_present"),func.count(SolarReading.ts).label("ts_present"),func.count(SolarReading.inverter_id).label("inverter_id_present"),func.count(SolarReading.fn).label("fn_present"),func.count(SolarReading.addr).label("addr_present"),func.count(SolarReading.reg_count).label("reg_count_present"),func.count(SolarReading.regs).label("regs_present"),func.count(SolarReading.received_at).label("received_at_present")).first()
    total = result.total_records
    return {"total_records": total,"missing": {"reading_id": total - result.reading_id_present,"ts": total - result.ts_present,"inverter_id": total - result.inverter_id_present,"fn": total - result.fn_present,"addr": total - result.addr_present,"reg_count": total - result.reg_count_present,"regs": total - result.regs_present,"received_at": total - result.received_at_present}}

def get_ingestion_delay(db: Session):
    result = db.query(func.avg(func.extract("epoch",SolarReading.received_at - SolarReading.ts)).label("average_delay_seconds"),func.min(func.extract("epoch",SolarReading.received_at - SolarReading.ts)).label("minimum_delay_seconds"),func.max(func.extract("epoch",SolarReading.received_at - SolarReading.ts)).label("maximum_delay_seconds")).first()
    return {"average_delay_seconds": round(float(result.average_delay_seconds or 0), 2),"minimum_delay_seconds": round(float(result.minimum_delay_seconds or 0), 2), "maximum_delay_seconds": round(float(result.maximum_delay_seconds or 0), 2)}

def get_inverter_comparison(db: Session):
    results = (db.query(SolarReading.inverter_id,func.count(SolarReading.id).label("total_readings"),func.min(SolarReading.ts).label("first_reading"),func.max(SolarReading.ts).label("last_reading")).group_by(SolarReading.inverter_id).order_by(SolarReading.inverter_id).all())
    return [{"inverter_id": row.inverter_id,"total_readings": row.total_readings,"first_reading": row.first_reading,"last_reading": row.last_reading}for row in results]