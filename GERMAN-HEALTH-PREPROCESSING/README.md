# German Healthcare PDF Preprocessing — Colab

This subproject creates a structured, page-aware German healthcare pre-dataset from user-authorized Google Drive PDFs. It is a preprocessing starter, not a clinically annotated dataset.

## Google Drive paths

```text
My Drive/
└── RAG-GERMAN-HEALTH/
    ├── German-Books-Dataset-for-Healthcare/  # source PDFs; read-only
    └── GERMAN-HEALTH-PREPROCESSING/
        └── prepared_dataset/
```

The standalone Colab workflow should mount Drive, discover PDFs recursively, generate an inventory, extract text/OCR, keep one-based page provenance, create page-aware chunks, propose topic/pathology labels and maintain a rights manifest.

## Output design

- `metadata/inventory.csv`: filenames, size, page count and SHA-256.
- `private_local/documents.jsonl`: document-level metadata.
- `private_local/pages.jsonl`: one record per PDF page.
- `private_local/chunks.jsonl`: page-aware text chunks.
- `metadata/pathology_index.csv`: provisional topic labels for manual review.
- `by_pathology/<topic>/chunk_references.jsonl`: references to chunk IDs/pages, not duplicated full text.
- `metadata/rights_manifest.csv`: per-document rights review.
- `hf_release/`: generated only for explicitly rights-cleared sources.

Use a three-PDF pilot before processing all books. Preserve source PDFs unchanged.

## Rights gate

Book PDFs, extracted pages, chunks, images, tables and embeddings can remain protected by copyright. A source filename containing `libgen` must be treated as requiring review. Unknown or restricted rights are not eligible for public export or training. A private Hugging Face repo does not substitute for redistribution permission.

## Colab

Open the notebook in `notebooks/01_build_pre_dataset_colab.ipynb`, authorize Drive, confirm the correct source folder and execute sequentially. The notebook is a template for a Drive-hosted workflow; the actual data remain in your Drive and are not mirrored here.
