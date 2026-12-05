from medpdf.chunking import chunk_page


def test_chunk_page_preserves_page_and_source():
    page = {
        "source": "folder/report.pdf",
        "filename": "report.pdf",
        "document_title": "Report",
        "page": 7,
        "text": "Befund. " * 500,
        "ocr_used": False,
    }
    chunks = chunk_page(page, max_chars=500, overlap_chars=50)
    assert len(chunks) > 1
    assert all(item["page"] == 7 for item in chunks)
    assert all(item["source"] == "folder/report.pdf" for item in chunks)
    assert len({item["chunk_id"] for item in chunks}) == len(chunks)


def test_empty_page_returns_no_chunks():
    page = {"source": "x.pdf", "filename": "x.pdf", "page": 1, "text": "   "}
    assert chunk_page(page) == []
