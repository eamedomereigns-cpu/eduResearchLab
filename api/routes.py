from fastapi import APIRouter
from schemas.student import StudentInput, PredictionResponse
from services.predictor import predictor_service

router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
def predict_student_performance(data: StudentInput):
    prediction = predictor_service.predict(data.dict())
    return {"predicted_target": prediction}

@router.get("/health")
def health():
    return {"status": "ok"}
