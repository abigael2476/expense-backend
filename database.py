from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Create engine — connects to SQLite database
engine = create_engine("sqlite:///finance.db", echo=False)

# SessionLocal — creates sessions for interacting with the database
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)
