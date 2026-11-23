from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api import analysis, telemetry, recommendation, upload
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="RE:BOOT API",
    description="Backend API for Electronic Resurrection and Circular Intelligence",
    version="1.0.0"
)

# Configure CORS for Vite Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(analysis.router)
app.include_router(telemetry.router)
app.include_router(recommendation.router)
app.include_router(upload.router)

@app.get("/")
def root():
    return {"message": "RE:BOOT API is running."}