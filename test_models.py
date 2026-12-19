import pickle
# Scaricare preliminarmente il file nella cartella corrente

filename = 'models/sentiment_analysis_model.pkl'
with open(filename, 'rb') as f:
    loaded_pipeline = pickle.load(f)

# Testo da analizzare (lista di stringhe)
text_to_predict = ["This product is amazing! I love it."]

print(loaded_pipeline.classes_)
print(loaded_pipeline.predict_proba(text_to_predict))

prediction = loaded_pipeline.predict(text_to_predict)
print(prediction[0])