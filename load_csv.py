import pandas as pd
import ast
from database import SessionLocal
from models import SolarReading
CSV_FILE = "solar_data.csv"
df = pd.read_csv(CSV_FILE)
db = SessionLocal()
try:
    for _, row in df.iterrows():
        reading = SolarReading(id=int(row["id"]),reading_id=str(row["reading_id"]),ts=pd.to_datetime(row["ts"]),inverter_id=int(row["inverter_id"]),fn=int(row["fn"]),addr=int(row["addr"]),reg_count=int(row["reg_count"]),regs=ast.literal_eval(row["regs"]),received_at=pd.to_datetime(row["received_at"]))
        db.add(reading)
    db.commit()
    print(f"Successfully loaded {len(df)} records.")
except Exception as e:
    db.rollback()
    print("Error:", e)
finally:
    db.close()
    