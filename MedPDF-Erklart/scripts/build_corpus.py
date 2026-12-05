from __future__ import annotations

import argparse
import json
from pathlib import Path
from tqdm.auto import tqdm

from medpdf.config import get_settings
from medpdf.pdf_ingest import discover_pdfs, extract_pdf_pages, inventory_pdfs, write_inventory_csv
from medpdf.chunking import chunk_page
from medpdf.indexing import build_index


def main():
    settings = get_settings()
    parser = argparse.ArgumentParser(description="Inventory, extract, chunk and index German healthcare PDFs")
    parser.add_argument("--pdf-root", default=str(settings.pdf_root))
    parser.add_argument("--artifacts", default=str(settings.artifacts_dir))
    parser.add_argument("--ocr", action="store_true")
    parser.add_argument("--skip-index", action="store_true")
    parser.add_argument("--embedding-model", default=settings.embedding_model)
    args = parser.parse_args()

    pdf_root = Path(args.pdf_root).expanduser()
    artifacts = Path(args.artifacts).expanduser()
    artifacts.mkdir(parents=True, exist_ok=True)
    pdfs = discover_pdfs(pdf_root)
    if not pdfs:
        raise SystemExit(f"No PDF files found under: {pdf_root}")

    print(f"Found {len(pdfs)} PDFs under: {pdf_root}")
    write_inventory_csv(inventory_pdfs(pdf_root), artifacts / "inventory.csv")
    chunks_path = artifacts / "chunks.jsonl"
    page_count = chunk_count = 0
    with chunks_path.open("w", encoding="utf-8") as stream:
        for pdf_path in tqdm(pdfs, desc="Extracting PDFs"):
            for page in extract_pdf_pages(pdf_path, ocr=args.ocr, root=pdf_root):
                page_count += 1
                for chunk in chunk_page(page, max_chars=settings.chunk_size_chars,
                                        overlap_chars=settings.chunk_overlap_chars):
                    stream.write(json.dumps(chunk, ensure_ascii=False) + "\n")
                    chunk_count += 1
    print(f"Pages processed: {page_count}; chunks created: {chunk_count}")
    print(f"Inventory: {artifacts / 'inventory.csv'}")
    print(f"Chunks: {chunks_path}")
    if not args.skip_index:
        meta = build_index(chunks_path, artifacts / "index", model_name=args.embedding_model)
        print("Index created:", meta)


if __name__ == "__main__":
    main()
