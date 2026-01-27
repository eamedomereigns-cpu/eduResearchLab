from fastapi import APIRouter, HTTPException
from schemas.student import StudentInput, PredictionResponse
from services.predictor import predictor_service
from utils.logger import get_logger

logger = get_logger(__name__)
router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
def predict_student_performance(data: StudentInput):

    try:
        logger.info("Received prediction request")
        prediction = predictor_service.predict(data.dict())
        logger.info(f"Prediction successful: {prediction}")
        return {"predicted_target": prediction}
    except Exception as e:
        logger.error(f"Prediction failed: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )

@router.get("/health")
def health_check():
    
    try:
        model_ready = predictor_service.model is not None
        return {
            "status": "ok",
            "model_loaded": model_ready,
            "message": "API is running"
        }
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return {
            "status": "error",
            "model_loaded": False,
            "message": str(e)
        }
