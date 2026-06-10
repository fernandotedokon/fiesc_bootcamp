import json


def calculate_metrics(df):

    if df.empty:

        return {
            "total_images": 0,
            "total_cracks": 0,
            "avg_cracks": 0,
            "avg_confidence": 0
        }

    total_images = len(df)

    total_cracks = int(
        df["total_detections"].sum()
    )

    confidences = []

    for detection_json in df["detections"]:

        detections = json.loads(
            detection_json
        )

        for d in detections:

            confidences.append(
                d["confidence"]
            )

    avg_confidence = (
        round(
            sum(confidences) /
            len(confidences),
            4
        )
        if confidences
        else 0
    )

    avg_cracks = round(
        total_cracks /
        total_images,
        2
    )

    return {
        "total_images": total_images,
        "total_cracks": total_cracks,
        "avg_cracks": avg_cracks,
        "avg_confidence": avg_confidence
    }