from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer

from .chunking import iter_jsonl


def _tokens(text: str) -> list[str]:
    return re.findall(r"[\wÄÖÜäöüß]+", text.lower(), flags=re.UNICODE)


class HybridRetriever:
    def __init__(self, index_dir: str | Path):
        self.index_dir = Path(index_dir)
        meta_path = self.index_dir / "index_meta.json"
        vectors_path = self.index_dir / "embeddings.npy"
        chunks_path = self.index_dir / "indexed_chunks.jsonl"
        for required in (meta_path, vectors_path, chunks_path):
            if not required.exists():
                raise FileNotFoundError(f"Missing index file: {required}. Build the index first.")
        self.meta = json.loads(meta_path.read_text(encoding="utf-8"))
        self.chunks = list(iter_jsonl(chunks_path))
        self.vectors = np.load(vectors_path, mmap_mode="r")
        if len(self.chunks) != self.vectors.shape[0]:
            raise ValueError("Index mismatch: chunk count and embedding count differ.")
        self.model = SentenceTransformer(self.meta["embedding_model"])
        self.bm25 = BM25Okapi([_tokens(item["text"]) for item in self.chunks])

    def search(self, question: str, *, top_k: int = 6, dense_k: int = 20,
               bm25_k: int = 20, rrf_k: int = 60) -> list[dict]:
        if not question.strip():
            raise ValueError("Question cannot be empty")
        query_text = "query: " + question if "e5" in self.meta["embedding_model"].lower() else question
        query_vector = self.model.encode(
            [query_text], convert_to_numpy=True, normalize_embeddings=True
        )[0].astype("float32")
        dense_scores = np.asarray(self.vectors @ query_vector).reshape(-1)
        dense_ids = np.argsort(-dense_scores)[:min(dense_k, len(self.chunks))]
        bm25_scores = np.asarray(self.bm25.get_scores(_tokens(question)), dtype="float32")
        bm25_order = np.argsort(-bm25_scores)
        bm25_ids = [int(idx) for idx in bm25_order if bm25_scores[idx] > 0][:min(bm25_k, len(self.chunks))]

        fused: dict[int, dict] = {}
        for rank, idx in enumerate(dense_ids, start=1):
            fused.setdefault(int(idx), {"rrf_score": 0.0})
            fused[int(idx)]["rrf_score"] += 1.0 / (rrf_k + rank)
            fused[int(idx)]["dense_score"] = float(dense_scores[idx])
        for rank, idx in enumerate(bm25_ids, start=1):
            fused.setdefault(int(idx), {"rrf_score": 0.0})
            fused[int(idx)]["rrf_score"] += 1.0 / (rrf_k + rank)
            fused[int(idx)]["bm25_score"] = float(bm25_scores[idx])

        ranked = sorted(fused.items(), key=lambda pair: pair[1]["rrf_score"], reverse=True)
        hits = []
        for idx, scores in ranked[:top_k]:
            hit = dict(self.chunks[idx])
            hit.update(scores)
            hits.append(hit)
        return hits
