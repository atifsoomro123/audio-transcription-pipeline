# Audio Transcription Pipeline

A simple transcription service built using FastAPI and OpenAI Whisper.

## Features

- Upload WAV or MP3 files
- Speech-to-text transcription
- Segment-level timestamps
- REST API
- JSON output

## Installation

bash
pip install -r requirements.txt


## Run

bash
python run.py


API available at:

text
http://localhost:8000/docs


## Endpoint

### POST /transcribe

Upload audio file.

Example Response:

json
{
  "filename": "sample.wav",
  "transcript": "Hello everyone.",
  "segments": [
    {
      "start": 0.0,
      "end": 2.5,
      "text": "Hello everyone."
    }
  ]
}