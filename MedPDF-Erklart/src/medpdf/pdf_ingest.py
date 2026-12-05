from __future__ import annotations

import csv
import hashlib
import io
from pathlib import Path
from typing import Iterator

import fitz


def discover_pdfs(root: str | Path) -> list[Path]:
    """Recursively discover PDFs without modifying the source directory."""
    root = Path(root).expanduser()
    if not root.exists():
        raise FileNotFoundError(f"PDF folder not found: {root}. Mount Drive and check PDF_ROOT.")
    if not root.is_dir():
        raise NotADirectoryError(f"PDF_ROOT must be a directory: {root}")
    return sorted(p for p in root.rglob("*") if p.is_file() and p.suffix.lower() == ".pdf")


def sha256_file(path: str | Path, block_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(block_size), b""):
            digest.update(block)
    return digest.hexdigest()


def inventory_pdfs(root: str | Path) -> list[dict]:
    """Return inventory metadata without extracting or publishing document content."""
    root = Path(root).expanduser()
    rows = []
    for path in discover_pdfs(root):
        try:
            with fitz.open(path) as doc:
                pages = len(doc)
                metadata = doc.metadata or {}
            size = path.stat().st_size
            rows.append({
                "filename": path.name,
                "relative_path": str(path.relative_to(root)),
                "absolute_path": str(path),
                "size_bytes": size,
                "size_mb": round(size / (1024 * 1024), 3),
                "page_count": pages,
                "sha256": sha256_file(path),
                "pdf_title": metadata.get("title") or "",
                "pdf_author": metadata.get("author") or "",
                "status": "ok",
                "error": "",
            })
        except Exception as exc:
            rows.append({
                "filename": path.name,
                "relative_path": str(path.relative_to(root)),
                "absolute_path": str(path),
                "size_bytes": path.stat().st_size if path.exists() else 0,
                "size_mb": 0,
                "page_count": 0,
                "sha256": "",
                "pdf_title": "",
                "pdf_author": "",
                "status": "error",
                "error": str(exc),
            })
    return rows


def write_inventory_csv(rows: list[dict], output_path: str | Path) -> Path:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0].keys()) if rows else [
        "filename", "relative_path", "absolute_path", "size_bytes", "size_mb",
        "page_count", "sha256", "pdf_title", "pdf_author", "status", "error"
    ]
    with output_path.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return output_path


def _ocr_page(page: fitz.Page, dpi: int = 220, language: str = "deu+eng") -> str:
    """OCR one page. Requires Tesseract, German trained data, pytesseract and Pillow."""
    try:
        import pytesseract
        from PIL import Image
    except ImportError as exc:
        raise RuntimeError("Install the optional OCR dependencies and Tesseract with deu+eng data.") from exc
    scale = dpi / 72.0
    pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)
    image = Image.open(io.BytesIO(pix.tobytes("png")))
    try:
        return pytesseract.image_to_string(image, lang=language)
    except Exception as exc:
        raise RuntimeError("Tesseract OCR failed; verify that deu is installed.") from exc


def extract_pdf_pages(pdf_path: str | Path, *, ocr: bool = False,
                      ocr_min_chars: int = 40, root: str | Path | None = None) -> Iterator[dict]:
    """Yield page-level text with stable one-based PDF citations."""
    pdf_path = Path(pdf_path)
    relative = str(pdf_path.relative_to(root)) if root else pdf_path.name
    with fitz.open(pdf_path) as doc:
        document_title = (doc.metadata or {}).get("title") or pdf_path.stem
        for page_index, page in enumerate(doc):
            text = page.get_text("text", sort=True).strip()
            ocr_used = False
            if ocr and len(text) < ocr_min_chars:
                ocr_text = _ocr_page(page).strip()
                if len(ocr_text) > len(text):
                    text, ocr_used = ocr_text, True
            yield {
                "source": relative,
                "filename": pdf_path.name,
                "document_title": document_title,
                "page": page_index + 1,
                "text": text,
                "ocr_used": ocr_used,
                "page_char_count": len(text),
            }
