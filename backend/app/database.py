import sqlite3

from app.config import DATABASE_PATH


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def init_db():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections(
            id TEXT PRIMARY KEY,
            image_path TEXT,
            total_detections INTEGER,
            detections TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_detection(
    image_id,
    image_path,
    total_detections,
    detections_json
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO detections(
            id,
            image_path,
            total_detections,
            detections
        )
        VALUES (?, ?, ?, ?)
    """, (
        image_id,
        image_path,
        total_detections,
        detections_json
    ))

    conn.commit()
    conn.close()


def get_detections():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM detections
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows
