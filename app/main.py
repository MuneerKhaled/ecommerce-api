
from fastapi import FastAPI

from .database import Base, engine
from .routers import products


# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="E-Commerce API",
    description="API for managing products",
    version="1.3.0",
)


# Include product routes
app.include_router(
    products.router,
    prefix="/api",
    tags=["Products"]
)


# Home endpoint
@app.get("/", tags=["General"])
def home():
    return {
        "message": "Welcome to E-Commerce API",
        "version": "1.3.0",
        "status": "success"
    }


# Health endpoint
@app.get("/health", tags=["General"])
def health():
    return {
        "service": "E-Commerce API",
        "status": "operational"
    }


# About endpoint
@app.get("/about", tags=["General"])
def about():
    return {
        "project": "E-Commerce API",
        "framework": "FastAPI",
        "database": "SQLite",
        "version": "1.3.0"
    }
