from __future__ import annotations

from .config import get_settings
from .llm import generate_answer
from .retrieval import HybridRetriever


def answer_question(question: str, retriever: HybridRetriever | None = None,
                    top_k: int | None = None) -> dict:
    settings = get_settings()
    retriever = retriever or HybridRetriever(settings.artifacts_dir / "index")
    hits = retriever.search(question, top_k=top_k or settings.top_k)
    answer = generate_answer(
        question, hits, provider=settings.llm_provider,
        ollama_base_url=settings.ollama_base_url,
        ollama_model=settings.ollama_model,
        hf_model=settings.hf_model,
    )
    return {"question": question, "answer": answer, "sources": hits}
