import os

import uvicorn
from chromadb.config import Settings
from chromadb.server.fastapi import FastAPI as ChromaFastAPI

# Configure ChromaDB via environment variables
settings = Settings(
    chroma_api_impl="chromadb.api.segment.SegmentAPI",
    is_persistent=os.getenv("IS_PERSISTENT", "1").lower() in ("1", "true"),
    persist_directory=os.getenv("PERSIST_DIRECTORY", "/chroma/chroma"),
    allow_reset=os.getenv("ALLOW_RESET", "false").lower() in ("1", "true"),
    anonymized_telemetry=False,
)

# Build the ASGI app from ChromaDB's FastAPI server
_chroma_server = ChromaFastAPI(settings)
app = _chroma_server.app()

if __name__ == "__main__":
    host = os.getenv("CHROMA_HOST", "0.0.0.0")
    port = int(os.getenv("CHROMA_PORT", "8000"))
    log_level = os.getenv("LOG_LEVEL", "info")

    uvicorn.run(
        "server:app",
        host=host,
        port=port,
        log_level=log_level,
    )
