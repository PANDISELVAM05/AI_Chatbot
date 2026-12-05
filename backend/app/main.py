from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database.connection import engine, Base, get_db
from app.models.user import User

app = FastAPI()

# Create tables if they do not exist
Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "FastAPI is running"}


@app.get("/database-check")
def database_check(db: Session = Depends(get_db)):

    db.execute(text("SELECT 1"))

    return {
        "message": "PostgreSQL connected successfully"
    }
