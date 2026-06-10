import json
import pandas as pd


def explode_detections(df):

    rows = []

    for _, row in df.iterrows():

        detections = json.loads(
            row["detections"]
        )

        for detection in detections:

            rows.append({
                "id": row["id"],
                "created_at": row["created_at"],
                "confidence": detection["confidence"],
                "class_name": detection["class_name"]
            })

    return pd.DataFrame(rows)