from pathlib import Path
import shutil

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException
)

from app.database import (
    init_db,
    get_detections
)

from app.services import (
    process_image
)

from app.config import (
    UPLOAD_DIR
)


app = FastAPI(
    title="Crack Detection API",
    version="1.0.0"
)


@app.on_event("startup")
def startup():

    init_db()


@app.get("/")
def root():

    return {
        "application": "Crack Detection API",
        "version": "1.0.0"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post("/predict")
async def predict(
    file: UploadFile = File(...)
):

    if not file.filename:

        raise HTTPException(
            status_code=400,
            detail="Arquivo inválido"
        )

    file_path = (
        UPLOAD_DIR /
        file.filename
    )

    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    result = process_image(
        str(file_path)
    )

    return result


@app.get("/detections")
def detections():

    rows = get_detections()

    return {
        "total": len(rows),
        "data": rows
    }