
import pytest
from app.model import SentimentModel


@pytest.fixture(scope="module")
def model():
    return SentimentModel()

def test_good_review(model):
    text_to_predict = "This product is amazing! I love it."
    sentiment, confidence = model.predict(text_to_predict)
    assert sentiment == "positive"
    assert isinstance(confidence, float)
    assert 0.0 <= confidence <= 1.0


def test_bad_review(model):
    text_to_predict = "Terrible product, completely broken and useless. Worst purchase ever."
    sentiment, confidence = model.predict(text_to_predict)
    assert sentiment == "negative"
    assert isinstance(confidence, float)
    assert 0.0 <= confidence <= 1.0