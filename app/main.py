import time
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from .metrics import PREDICTIONS_TOTAL, PREDICTION_ERRORS, PREDICTION_LATENCY
from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel
from .model import SentimentModel

sentiment_model = SentimentModel()

class ReviewRequest(BaseModel):
    review: str

class ReviewResponse(BaseModel):
    sentiment: str
    confidence: float


app = FastAPI()

#endpoint per verificare lo stato del container 
@app.get("/health")
async def health():
    return {"status": "ok"}

#endpoint per esportare le metriche di Prometheus
@app.get("/metrics")
async def metrics() -> Response:
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)

#endpoint per predire il sentiment di una recensione
@app.post("/predict", response_model=ReviewResponse)
async def predict(payload: ReviewRequest) -> ReviewResponse:
    start_time = time.perf_counter()

    try:
        #se la recensione è vuota, incrementa l'errore e solleva un'eccezione
        if not payload.review.strip():
            PREDICTION_ERRORS.labels(error_type="empty_review").inc()
            raise HTTPException(status_code=400, detail="La recensione non può essere vuota")
        sentiment, confidence = sentiment_model.predict(payload.review)
        PREDICTIONS_TOTAL.labels(sentiment=sentiment).inc()
        return ReviewResponse(sentiment=sentiment, confidence=confidence)

    except HTTPException:
        raise

    except Exception:
        PREDICTION_ERRORS.labels(error_type="model_error").inc()
        raise HTTPException(status_code=500, detail="Server Error")

    finally:
        #calcolo il tempo impiegato per fare la predizione e lo aggiungo all'istogramma
        end_time = time.perf_counter()
        duration = end_time - start_time
        PREDICTION_LATENCY.observe(duration)
        


    