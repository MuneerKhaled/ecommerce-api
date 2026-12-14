
from fastapi import FastAPI

from .database import Base, engine
from .routers import products


# Initialize database
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="E-Commerce API",
    description="A REST API for managing an online store",
    version="1.0.0",
)


# Register product routes
app.include_router(
    products.router,
    prefix="/api/products",
    tags=["Products"]
)


# Root endpoint
@app.get("/")
def root():
    return {
        "message": "Welcome to E-Commerce API",
        "status": "success"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "E-Commerce API"
    }
