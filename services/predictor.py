import pandas as pd
import joblib
from core.config import MODEL_PATH
from utils.logger import get_logger

logger = get_logger(__name__)

class PredictorService:
    def __init__(self):
        logger.info("Loading ML model...")
        self.model = joblib.load(MODEL_PATH)
        logger.info("Model loaded successfully.")

    def predict(self, payload: dict) -> float:
        df = pd.DataFrame([payload])
        prediction = self.model.predict(df)[0]
        return round(float(prediction), 2)


predictor_service = PredictorService()
