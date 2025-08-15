from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.auth import router as auth_router

app = FastAPI(
    title="FastAPI Authentication API",
    description="A FastAPI backend with PostgreSQL, JWT authentication, and user management",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)


@app.get("/")
async def root():
    return {"message": "FastAPI Authentication API is running!"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}