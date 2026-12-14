from sqlalchemy import Column, Integer, String, DateTime, JSON
from database import Base
class SolarReading(Base):
    __tablename__ = "solar_readings"
    id = Column(Integer, primary_key=True, index=True)
    reading_id = Column(String, unique=True, index=True)
    ts = Column(DateTime)
    inverter_id = Column(Integer)
    fn = Column(Integer)
    addr = Column(Integer)
    reg_count = Column(Integer)
    regs = Column(JSON)
    received_at = Column(DateTime)