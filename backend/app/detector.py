from ultralytics import YOLO

from app.config import (
    MODEL_PATH,
    CONFIDENCE_THRESHOLD
)


class CrackDetectorYOLO:

    def __init__(self):

        self.model = YOLO(str(MODEL_PATH))

    def predict(self, image_path):

        results = self.model(
            image_path,
            conf=CONFIDENCE_THRESHOLD
        )

        detections = []

        for result in results:

            for box in result.boxes:

                class_id = int(box.cls[0])

                detections.append({
                    "confidence": round(
                        float(box.conf[0]),
                        4
                    ),
                    "class_id": class_id,
                    "class_name": self.model.names[class_id],
                    "bbox": box.xyxy[0].tolist()
                })

        return detections

    def save_annotated_image(
        self,
        image_path,
        output_path
    ):

        results = self.model(image_path)

        annotated = results[0].plot()

        import cv2

        cv2.imwrite(
            output_path,
            annotated
        )