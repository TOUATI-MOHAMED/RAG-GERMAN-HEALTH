# Architecture — Google Colab + Drive

```text
Google Drive: RAG-GERMAN-HEALTH
  ├── German Books Dataset for Healthcare/  (read-only source PDFs)
  └── MedPDF-Erklart/
      ├── src/medpdf/                        (Python package)
      ├── notebooks/                         (Colab workflow)
      ├── scripts/                           (CLI helpers)
      ├── docs/
      ├── tests/
      └── artifacts/                         (private generated outputs)

Google Colab runtime
  ├── mounts Drive after user authorization
  ├── installs the project with pip -e
  ├── extracts PDF pages
  ├── creates page-aware chunks
  ├── creates multilingual embeddings
  ├── combines dense and BM25 retrieval with RRF
  └── optionally runs Transformers on a Colab GPU
```

## Separation of data and code
The PDF source directory is read-only. Generated artifacts are written under the project artifacts directory. Do not commit PDFs, extracted text, chunks or embeddings to this public repository.

## Retrieval
Dense embeddings use multilingual-e5-small with explicit E5 query/passsage prefixes. BM25 provides exact-term matching. RRF combines rankings. Exact NumPy cosine search is a baseline; benchmark FAISS/Qdrant before scaling.

## Generation
The default provider is retrieval-only. Enable Transformers only after verifying evidence quality and Colab data governance.
