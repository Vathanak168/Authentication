from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import auth, users

# Automatically create all SQLite database tables on application start
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI JWT Authentication Service",
    description="A production-ready FastAPI backend with solid JWT Authentication and SQLite storage.",
    version="1.0.0"
)

# Configure CORS (Cross-Origin Resource Sharing)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with specific frontend domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
def read_root():
    """Welcome endpoint providing health status and documentation paths"""
    return {
        "message": "Welcome to the FastAPI JWT Authentication API!",
        "status": "Healthy",
        "docs_url": "/docs",
        "redoc_url": "/redoc"
    }
