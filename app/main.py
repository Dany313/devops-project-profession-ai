from fastapi import FastAPI
from pydantic import BaseModel
from .model import SentimentModel

sentiment_model = SentimentModel()

class ReviewRequest(BaseModel):
    review: str

class ReviewResponse(BaseModel):
    sentiment: str
    confidence: float

app = FastAPI()


@app.post("/predict", response_model=ReviewResponse)
async def predict(payload: ReviewRequest) -> ReviewResponse:
    sentiment, confidence = sentiment_model.predict(payload.review)
    print(sentiment, confidence)
    return ReviewResponse(sentiment=sentiment, confidence=confidence)