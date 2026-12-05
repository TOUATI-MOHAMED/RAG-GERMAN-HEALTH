from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Iterable, Iterator


def _clean_text(text: str) -> str:
    text = text.replace("\x00", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def _window_text(text: str, max_chars: int, overlap_chars: int) -> list[str]:
    """Split a single PDF page without crossing page boundaries."""
    if len(text) <= max_chars:
        return [text] if text else []
    chunks = []
    start = 0
    text_len = len(text)
    while start < text_len:
        end = min(start + max_chars, text_len)
        if end < text_len:
            candidate = max(
                text.rfind("\n", start + max_chars // 2, end),
                text.rfind(". ", start + max_chars // 2, end),
                text.rfind("; ", start + max_chars // 2, end),
            )
            if candidate > start:
                end = candidate + 1
        part = text[start:end].strip()
        if part:
            chunks.append(part)
        if end >= text_len:
            break
        start = max(start + 1, end - overlap_chars)
    return chunks


def chunk_page(page_record: dict, *, max_chars: int = 2200, overlap_chars: int = 300) -> list[dict]:
    if max_chars < 300:
        raise ValueError("max_chars should be at least 300")
    if overlap_chars < 0 or overlap_chars >= max_chars:
        raise ValueError("overlap_chars must be >= 0 and smaller than max_chars")
    text = _clean_text(page_record.get("text", ""))
    if not text:
        return []
    windows = _window_text(text, max_chars, overlap_chars)
    output = []
    for index, window in enumerate(windows):
        stable_id = f"{page_record['source']}::p{page_record['page']}::c{index + 1}"
        output.append({
            "chunk_id": stable_id,
            "source": page_record["source"],
            "filename": page_record["filename"],
            "document_title": page_record.get("document_title", ""),
            "page": int(page_record["page"]),
            "chunk_on_page": index + 1,
            "ocr_used": bool(page_record.get("ocr_used", False)),
            "text": window,
            "char_count": len(window),
            "approx_word_count": len(window.split()),
        })
    return output


def write_jsonl(records: Iterable[dict], output_path: str | Path) -> int:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with output_path.open("w", encoding="utf-8") as stream:
        for record in records:
            stream.write(json.dumps(record, ensure_ascii=False) + "\n")
            count += 1
    return count


def iter_jsonl(input_path: str | Path) -> Iterator[dict]:
    with Path(input_path).open("r", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            if line.strip():
                try:
                    yield json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Invalid JSONL at line {line_number}: {exc}") from exc
