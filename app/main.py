from fastapi import FastAPI, UploadFile, File
from app.utils import save_uploaded_file
from app.transcription import transcribe_audio

app = FastAPI(
    title="Audio Transcription API",
    version="1.0"
)

@app.get("/")
def home():
    return {"message": "Transcription Service Running"}

@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):

    filepath = save_uploaded_file(file)

    result = transcribe_audio(filepath)

    return {
        "filename": file.filename,
        "transcript": result["text"],
        "segments": result["segments"]
    }