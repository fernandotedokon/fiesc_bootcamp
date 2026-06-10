from pydantic import BaseModel
from typing import List


class Detection(BaseModel):
    confidence: float
    class_id: int
    class_name: str
    bbox: List[float]


class PredictionResponse(BaseModel):
    image_id: str
    total_detections: int
    detections: List[Detection]
    