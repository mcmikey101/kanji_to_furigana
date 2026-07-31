from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from back.app.logger import setup_logging

from back.app.services.pipeline import ProcessingPipeline
from back.app.schemas.furigana_request import FuriganaRequest

setup_logging()

app = FastAPI()
pipeline = ProcessingPipeline()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/furigana")
async def furigana(request: FuriganaRequest):
    token_metadata = pipeline.process(request.text)
    return token_metadata
