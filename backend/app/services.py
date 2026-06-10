import json

from app.database import save_detection
from app.detector import CrackDetectorYOLO
from app.utils import generate_image_id


detector = CrackDetectorYOLO()


def process_image(image_path):

    image_id = generate_image_id()

    detections = detector.predict(
        image_path
    )

    save_detection(
        image_id=image_id,
        image_path=image_path,
        total_detections=len(detections),
        detections_json=json.dumps(detections)
    )

    return {
        "image_id": image_id,
        "total_detections": len(detections),
        "detections": detections
    }