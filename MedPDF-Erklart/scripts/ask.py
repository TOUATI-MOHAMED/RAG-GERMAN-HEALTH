from __future__ import annotations

import argparse
from medpdf.config import get_settings
from medpdf.retrieval import HybridRetriever
from medpdf.llm import generate_answer


def main():
    settings = get_settings()
    parser = argparse.ArgumentParser(description="Ask about indexed German healthcare PDFs")
    parser.add_argument("question")
    parser.add_argument("--top-k", type=int, default=settings.top_k)
    parser.add_argument("--provider", choices=["none", "ollama", "transformers"], default=settings.llm_provider)
    args = parser.parse_args()
    retriever = HybridRetriever(settings.artifacts_dir / "index")
    hits = retriever.search(args.question, top_k=args.top_k)
    answer = generate_answer(
        args.question, hits, provider=args.provider,
        ollama_base_url=settings.ollama_base_url,
        ollama_model=settings.ollama_model,
        hf_model=settings.hf_model,
    )
    print("\nANSWER\n======\n")
    print(answer)
    print("\nRETRIEVED SOURCES\n=================")
    for hit in hits:
        print(f"- {hit['source']} | page {hit['page']} | RRF={hit['rrf_score']:.4f}")


if __name__ == "__main__":
    main()
