# Solar Data Analytics API

A Python-based REST API for managing, storing, and analyzing solar inverter readings using FastAPI, SQLAlchemy, Pydantic, and PostgreSQL.

## Project Overview

The Solar Data Analytics API provides endpoints to manage solar inverter readings and retrieve analytical insights. It supports data ingestion, database operations, filtering, and data-quality analysis.

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Pandas
- Uvicorn
- Python-dotenv

## Key Features

- REST API for solar reading management.
- Create and retrieve solar reading records.
- PostgreSQL database integration using SQLAlchemy.
- Request and response validation using Pydantic.
- Reading count and inverter-wise analytics.
- Date-wise and hourly reading analysis.
- Inverter comparison.
- Data-quality analysis, including duplicate and missing data checks.
- Ingestion-delay analysis.
- Interactive API documentation using Swagger UI.

## Project Structure

```text
solar_data_pydantic_task/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── analytics.py
├── load_csv.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd solar_data_pydantic_task
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database

Create a `.env` file in the project root directory:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/database_name
```

Replace the placeholders with your PostgreSQL database credentials and database name.

Ensure PostgreSQL is running and the configured database exists.

### 5. Run the application

```bash
uvicorn main:app --reload
```

### 6. Access API documentation

Open the following URL in your browser:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API health check |
| POST | `/readings` | Create a solar reading |
| GET | `/readings` | Retrieve readings |
| GET | `/readings/{reading_id}` | Retrieve a specific reading |
| GET | `/analytics/readings/count` | Total reading count |
| GET | `/analytics/inverters` | Inverter summary |
| GET | `/analytics/readings/by-date` | Date-wise analysis |
| GET | `/analytics/inverters/comparison` | Compare inverters |
| GET | `/analytics/inverters/{inverter_id}` | Individual inverter analytics |
| GET | `/analytics/data-quality/registers` | Register quality analysis |
| GET | `/analytics/data-quality/duplicates` | Duplicate reading analysis |
| GET | `/analytics/readings/by-hour` | Hourly reading analysis |
| GET | `/analytics/data-quality/missing` | Missing data analysis |
| GET | `/analytics/ingestion-delay` | Ingestion-delay analysis |

## Data

The application supports solar reading data ingestion and analysis. Local datasets and environment configuration files are intentionally excluded from version control.

## Author

**Bommireddy Mokshagna**

GitHub: https://github.com/moksha21-bmr