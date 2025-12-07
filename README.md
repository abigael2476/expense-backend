# Backend

FastAPI application for the Finance Tracker.

## Setup

1.  **Install dependencies:**
    ```bash
    pipenv install
    ```

2.  **Run Server:**
    ```bash
    pipenv run uvicorn app:app --reload --port 8000
    ```
    API: `http://localhost:8000`

## Database
- Uses SQLite (`finance.db`)
- To seed with sample data: `pipenv run python seed.py`

## Structure
- `app.py`: Main application and routes
- `models.py`: Database models
- `database.py`: DB connection
- `seed.py`: Sample data script
