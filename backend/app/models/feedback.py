
from pydantic import BaseModel, Field

class FeedbackRequest(BaseModel):
    query: str
    response: str
    rating: str = Field(..., pattern="^(helpful|not_helpful)$")
    comments: str = None
