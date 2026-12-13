
from fastapi import FastAPI

from .database import Base, engine
from .routers import users, products


# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="E-Commerce API",
    description="Backend API for an online shopping platform",
    version="1.3.0",
    docs_url="/docs",
    redoc_url="/redoc",
)


# Include routers
app.include_router(
    users.router,
    prefix="/api",
    tags=["Users"]
)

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


# Health check endpoint
@app.get("/health", tags=["General"])
def health():
    return {
        "service": "E-Commerce API",
        "status": "healthy"
    }
