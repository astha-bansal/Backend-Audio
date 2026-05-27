from fastapi import Form
from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Header
from fastapi import HTTPException
from fastapi.responses import StreamingResponse

from app.auth.security import verify_api_key
from app.services.audio_service import (
    save_chunk,
    mark_chunk_received,
    get_upload_status,
    complete_upload
)
import os

router = APIRouter()



@router.post("/upload-chunk")
async def upload_chunk(
    filename: str = Form(...),
    chunk_number: int = Form(...),
    total_chunks: int = Form(...),
    file: UploadFile = File(...),
    x_api_key: str = Header(...)
):

    if not verify_api_key(x_api_key):
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )

    chunk_data = await file.read()

    save_chunk(
        filename,
        chunk_data
    )

    mark_chunk_received(
        filename,
        chunk_number
    )

    status = get_upload_status(filename)

    if len(status["received_chunks"]) == total_chunks:

        complete_upload(filename)

        return {
            "message": "Upload complete",
            "filename": filename
        }
    return {
        "message": "Chunk received",
        "chunk_number": chunk_number
    }

@router.get("/upload-status/{filename}")
def upload_status(filename: str):

    return get_upload_status(filename)

@router.get("/demo-stream/{filename}")
def demo_stream(filename: str):

    path = f"uploads/{filename}"

    if not os.path.exists(path):
        raise HTTPException(
            status_code=404,
            detail="Audio not found"
        )
    def generate():
        with open(path, "rb") as audio:
            while chunk := audio.read(1024 * 1024):
                yield chunk

    return StreamingResponse(
        generate(),
        media_type="audio/mpeg"
    )

@router.get("/stream/{filename}")
def stream_audio(
        filename: str,
        x_api_key: str = Header(...)
):

    if not verify_api_key(x_api_key):
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )

    path = f"uploads/{filename}"

    if not os.path.exists(path):
        raise HTTPException(
            status_code=404,
            detail="Audio not found"
        )

    def generate():

        with open(path, "rb") as audio:

            while True:

                chunk = audio.read(1024 * 1024)

                if not chunk:
                    break

                yield chunk

    return StreamingResponse(
        generate(),
        media_type="audio/mpeg",
        headers={
            "Accept-Ranges": "bytes",
            "Content-Disposition": f'inline; filename="{filename}"'
        }
    )

@router.get("/audio/{filename}")
def audio_info(filename: str):

    path = f"uploads/{filename}"

    if not os.path.exists(path):
        raise HTTPException(
            status_code=404,
            detail="File not found"
        )

    return {
        "filename": filename,
        "size_bytes": os.path.getsize(path)
    }

@router.delete("/audio/{filename}")
def delete_audio(filename: str):

    path = f"uploads/{filename}"

    if not os.path.exists(path):
        raise HTTPException(
            status_code=404,
            detail="Not found"
        )

    os.remove(path)

    return {
        "message": "deleted"
    }