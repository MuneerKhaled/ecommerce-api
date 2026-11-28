from fastapi import FastAPI

from .database import Base, engine
from .routers import products


# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="E-Commerce API",
    description="API for managing products in an online store",
    version="1.2.0",
)


# Include product routes
app.include_router(
    products.router,
    prefix="/api/products",
    tags=["Products"]
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to E-Commerce API",
        "status": "success"
    }


# Health check endpoint
@app.get("/health")
def health():
    return {
        "service": "E-Commerce API",
        "status": "operational"
    }