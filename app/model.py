import pickle
import os
from dotenv import load_dotenv

load_dotenv()

filename = os.getenv("MODEL_PATH", "models/sentiment_analysis_model.pkl")
    
class SentimentModel():
    def __init__(self):
        with open(filename, 'rb') as f:
            loaded_pipeline = pickle.load(f)
        self.model = loaded_pipeline
    
    def predict(self, text: str) -> tuple[str, float]:
        sentiment = str(self.model.predict([text])[0])
        probas = self.model.predict_proba([text])[0]
        confidence = round(float(max(probas)), 4)
        return (sentiment, confidence)
    
