# MedPDF-Erklärt — Google Colab + Google Drive

A modular research starter for explaining German-language healthcare PDFs. This project is designed for Google Colab and a user-authorized Google Drive mount.

## Drive layout

```text
My Drive/
└── RAG-GERMAN-HEALTH/
    ├── German Books Dataset for Healthcare/  # private source PDFs
    └── MedPDF-Erklart/
        ├── src/medpdf/
        ├── notebooks/
        ├── scripts/
        ├── docs/
        ├── tests/
        └── artifacts/                        # generated, private
```

The notebooks also resolve the alternate folder spelling `German-Books-Dataset-for-Healthcare`. If both exist, select the intended folder explicitly.

## Colab workflow

1. Open `notebooks/00_drive_project_audit.ipynb` and authorize Drive.
2. Run `01_setup_and_inventory.ipynb`.
3. Run `02_extract_and_chunk.ipynb`.
4. Run `03_build_hybrid_index.ipynb`.
5. Run `04_ask_and_explain.ipynb` with retrieval-only mode first.
6. Run `05_evaluate_rag.ipynb` with human-reviewed gold evidence.

Install in Colab:

```python
%pip install -q -e "/content/drive/MyDrive/RAG-GERMAN-HEALTH/MedPDF-Erklart[app]"
```

The notebooks add `src/` to Python's import path as a safeguard.

## Technical baseline

- PDF parsing: PyMuPDF
- Optional OCR: Tesseract German + English
- Chunking: page-aware windows with overlap
- Embeddings: `intfloat/multilingual-e5-small`
- Dense retrieval: normalized cosine similarity
- Keyword retrieval: BM25
- Fusion: Reciprocal Rank Fusion
- Generation: Hugging Face Transformers in Colab (optional)
- UI: Streamlit (optional)

The default LLM provider is `none`, so users can inspect retrieved evidence before enabling generation.

## Data governance and safety

Source PDFs and derived text are not stored in this public repository. Do not publish copyrighted book PDFs, extracted pages/chunks, embeddings derived from restricted material, patient records, secrets, or Drive credentials. The source book filenames include a `libgen` indicator; verify rights title-by-title before redistribution or model training.

This is a research prototype, not a diagnostic or treatment system. See `docs/DATA_PRIVACY_AND_SAFETY.md` and the root `DATA_AND_RIGHTS_POLICY.md`.
