
from fastapi import APIRouter
from app.models.feedback import FeedbackRequest
from app.services.logging import log_interaction
import datetime

router = APIRouter()

@router.post("/")
async def submit_feedback(request: FeedbackRequest):
    await log_interaction({
        "timestamp": datetime.datetime.utcnow(),
        "type": "feedback",
        "data": request.dict()
    })
    return {"status": "success", "message": "Feedback received"}
