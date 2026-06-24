from pydantic import BaseModel

class TranscriptResponse(BaseModel):
    filename: str
    transcript: str
    segments: list