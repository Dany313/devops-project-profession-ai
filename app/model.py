import pickle
import os
from dotenv import load_dotenv

#caricamento delle variabili d'ambiente
load_dotenv()

#definizione del path del file del modello, se non viene trovato, viene usato il path di default
filename = os.getenv("MODEL_PATH", "models/sentiment_analysis_model.pkl")
    
class SentimentModel():
    #definizione della classe per la predizione del sentiment
    def __init__(self):
        with open(filename, 'rb') as f:
            loaded_pipeline = pickle.load(f)
        self.model = loaded_pipeline
    
    def predict(self, text: str) -> tuple[str, float]:
        sentiment = str(self.model.predict([text])[0])
        probas = self.model.predict_proba([text])[0]
        confidence = round(float(max(probas)), 4)
        return (sentiment, confidence)
    
