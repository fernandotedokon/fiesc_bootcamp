
from pathlib import Path
from ultralytics import YOLO

BASE_DIR = Path(__file__).resolve().parent

DATASET_YAML = BASE_DIR.parent / "datasets" / "dataset" / "data.yaml"

model = YOLO("yolov8n.pt")

model.train(
    data=str(DATASET_YAML),
    epochs=5,
    imgsz=320
)
