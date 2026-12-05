from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer

from .chunking import iter_jsonl, write_jsonl


def _passage_text(text: str, model_name: str) -> str:
    if "e5" in model_name.lower():
        return "passage: " + text
    return text


def build_index(chunks_path: str | Path, index_dir: str | Path, *,
                model_name: str = "intfloat/multilingual-e5-small",
                batch_size: int = 24) -> dict:
    """Create normalized dense embeddings for exact cosine retrieval."""
    chunks_path = Path(chunks_path)
    index_dir = Path(index_dir)
    index_dir.mkdir(parents=True, exist_ok=True)
    chunks = list(iter_jsonl(chunks_path))
    if not chunks:
        raise ValueError(f"No chunks found in {chunks_path}. Run PDF extraction first.")
    texts = [_passage_text(item["text"], model_name) for item in chunks]
    model = SentenceTransformer(model_name)
    vectors = model.encode(
        texts, batch_size=batch_size, show_progress_bar=True,
        convert_to_numpy=True, normalize_embeddings=True,
    ).astype("float32")
    np.save(index_dir / "embeddings.npy", vectors)
    write_jsonl(chunks, index_dir / "indexed_chunks.jsonl")
    meta = {
        "embedding_model": model_name,
        "chunk_count": len(chunks),
        "embedding_dimension": int(vectors.shape[1]),
        "normalized": True,
        "retrieval": "dense cosine + BM25 + reciprocal rank fusion",
    }
    (index_dir / "index_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return meta
