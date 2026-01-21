from fastapi import FastAPI, APIRouter, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import List, Optional
import uuid
from datetime import datetime, timezone
import re


ROOT_DIR = Path(__file__).parent
STATIC_DIR = ROOT_DIR / "static"
PDF_DIR = STATIC_DIR / "pdfs"

load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Mount static files
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    model_config = ConfigDict(extra="ignore")  # Ignore MongoDB's _id field
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Hello World"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.model_dump()
    status_obj = StatusCheck(**status_dict)
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = status_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.status_checks.insert_one(doc)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    # Exclude MongoDB's _id field from the query results
    status_checks = await db.status_checks.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for check in status_checks:
        if isinstance(check['timestamp'], str):
            check['timestamp'] = datetime.fromisoformat(check['timestamp'])
    
    return status_checks


# ============================================
# Email Subscription Models & Endpoints
# ============================================

class EmailSubscribeRequest(BaseModel):
    email: str
    language: str = "it"
    source: str = "landing_page"

class EmailSubscribeResponse(BaseModel):
    success: bool
    message: str

class EmailSubscriber(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: str
    language: str = "it"
    source: str = "landing_page"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

def is_valid_email(email: str) -> bool:
    """Simple email validation"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

@api_router.post("/email/subscribe", response_model=EmailSubscribeResponse)
async def subscribe_email(request: EmailSubscribeRequest):
    """
    Subscribe an email to the waiting list for Space Missions kit.
    """
    # Validate email format
    if not is_valid_email(request.email):
        raise HTTPException(status_code=400, detail="Invalid email format")
    
    # Check if email already exists
    existing = await db.email_subscribers.find_one({"email": request.email.lower()})
    if existing:
        return EmailSubscribeResponse(
            success=True,
            message="Email already registered" if request.language == "en" else "Email già registrata"
        )
    
    # Create subscriber
    subscriber = EmailSubscriber(
        email=request.email.lower(),
        language=request.language,
        source=request.source
    )
    
    # Save to database
    doc = subscriber.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    
    await db.email_subscribers.insert_one(doc)
    
    logger.info(f"New email subscriber: {request.email} (lang: {request.language})")
    
    return EmailSubscribeResponse(
        success=True,
        message="Successfully subscribed!" if request.language == "en" else "Iscrizione completata!"
    )

@api_router.get("/email/subscribers", response_model=List[EmailSubscriber])
async def get_email_subscribers():
    """
    Get all email subscribers (admin endpoint).
    """
    subscribers = await db.email_subscribers.find({}, {"_id": 0}).to_list(1000)
    
    for sub in subscribers:
        if isinstance(sub.get('created_at'), str):
            sub['created_at'] = datetime.fromisoformat(sub['created_at'])
    
    return subscribers

@api_router.get("/email/subscribers/count")
async def get_subscribers_count():
    """
    Get count of email subscribers.
    """
    count = await db.email_subscribers.count_documents({})
    return {"count": count}


# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()