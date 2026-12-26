from prometheus_client import Counter, Histogram

#metrica per contare il numero di predizioni per sentiment
PREDICTIONS_TOTAL = Counter(
    "prediction_total",
    "Numero totale di predizioni per sentiment",
    ["sentiment"]
)

#metrica per contare il numero di errori nelle predizioni
PREDICTION_ERRORS = Counter(
    "prediction_errors",
    "Numero di errori nelle predizioni",
    ['error_type']
)

#metrica per misurare il tempo impiegato per effettuare una predizione
PREDICTION_LATENCY = Histogram(
    "prediction_latency_seconds",
    "Tempo impiegato per fare una predizione",
    buckets=(0.0005, 0.001, 0.0025, 0.005, 0.01, 0.025, 0.05, 0.1, 0.5, 1.0)
)