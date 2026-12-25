from fastapi import FastAPI,Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.database import get_db

app=FastAPI(title="Inventory Management System")

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/health/db")
def health_db(db:Session=Depends(get_db)):
    db.execute(text("Select 1"))
    return {"database":"ok"}



