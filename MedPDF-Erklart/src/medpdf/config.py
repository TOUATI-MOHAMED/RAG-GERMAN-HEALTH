from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

DEFAULT_PDF_ROOT = "/content/drive/MyDrive/RAG-GERMAN-HEALTH/German Books Dataset for Healthcare"

@dataclass(frozen=True)
class Settings:
    pdf_root: Path
    artifacts_dir: Path
    embedding_model: str
    llm_provider: str
    ollama_base_url: str
    ollama_model: str
    hf_model: str
    chunk_size_chars: int
    chunk_overlap_chars: int
    ocr_enabled: bool
    ocr_min_chars: int
    top_k: int


def get_settings() -> Settings:
    """Read configuration from environment variables / .env."""
    return Settings(
        pdf_root=Path(os.getenv("PDF_ROOT", DEFAULT_PDF_ROOT)).expanduser(),
        artifacts_dir=Path(os.getenv("ARTIFACTS_DIR", "./artifacts")).expanduser(),
        embedding_model=os.getenv("EMBEDDING_MODEL", "intfloat/multilingual-e5-small"),
        llm_provider=os.getenv("LLM_PROVIDER", "none").strip().lower(),
        ollama_base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/"),
        ollama_model=os.getenv("OLLAMA_MODEL", "qwen2.5:3b"),
        hf_model=os.getenv("HF_MODEL", "Qwen/Qwen2.5-1.5B-Instruct"),
        chunk_size_chars=int(os.getenv("CHUNK_SIZE_CHARS", "2200")),
        chunk_overlap_chars=int(os.getenv("CHUNK_OVERLAP_CHARS", "300")),
        ocr_enabled=os.getenv("OCR_ENABLED", "false").lower() in {"1", "true", "yes"},
        ocr_min_chars=int(os.getenv("OCR_MIN_CHARS", "40")),
        top_k=int(os.getenv("TOP_K", "6")),
    )
