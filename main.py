from fastapi import FastAPI, Depends

from database.database import create_db_and_tables
from products import product_router

app = FastAPI(title="CRUD With Database")

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/health")
def check_health():
    return {
        "message": "Successfully",
        "date": []
    }

app.include_router(product_router, prefix="/products")