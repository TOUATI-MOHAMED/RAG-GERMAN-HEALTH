# RAG-GERMAN-HEALTH

Colab-first research workspace for **MedPDF-Erklärt**, a German-language healthcare PDF explanation system built around document processing, evidence-grounded Hybrid RAG, evaluation, and optional QLoRA instruction fine-tuning.

> **Data notice:** This public repository contains code, notebooks, templates, and documentation only. It does not contain the source medical books/PDFs, extracted book text, page/chunk JSONL, embeddings, vector indexes, patient records, model checkpoints, or trained adapters. Do not add these materials unless you have verified the relevant rights and privacy basis.

## Repository layout

- `MedPDF-Erklart/` — modular Colab/Drive application: PDF ingestion, chunking, embedding/indexing, retrieval, LLM answer generation, Streamlit demo, tests, and ordered Colab notebooks.
- `GERMAN-HEALTH-PREPROCESSING/` — self-contained Colab preprocessing notebook and documentation for inventory, extraction, OCR, page-aware chunking, pathology/topic indexing, and rights review.
- `MedPDF-Erklart-Training/` — QLoRA/SFT training notebook, schema templates, and training guidance.
- `releases/` — downloadable source bundles corresponding to the directories above.

## Google Drive layout expected by the notebooks

```text
My Drive/
└── RAG-GERMAN-HEALTH/
    ├── German-Books-Dataset-for-Healthcare/   # local/private source PDFs
    ├── MedPDF-Erklart/                        # project code and generated artifacts
    └── GERMAN-HEALTH-PREPROCESSING/           # preprocessing outputs
```

The Colab notebooks mount Drive only after you authorize the Google account in your own Colab session. This GitHub repository does not have access to your Drive.

## Start in Google Colab

1. Open the repository in GitHub and download the relevant ZIP from `releases/`, or clone this repository from a Colab cell.
2. Open the requested `.ipynb` notebook with Google Colab.
3. Run the Drive mount/verification cells and authorize access.
4. Confirm the exact source folder path and inspect the inventory.
5. Process a small pilot (for example, three PDFs) before processing the full collection.
6. Review extraction quality, page citations, topic labels, and rights status before indexing or training.

## Suggested workflow

1. **Preprocess:** inventory PDFs, compute SHA-256 checksums, extract page text, optionally OCR scanned pages, and create page-aware chunks.
2. **Build retrieval:** multilingual embeddings + BM25 + Reciprocal Rank Fusion (RRF), optionally followed by a cross-encoder reranker.
3. **Explain:** answer in German using retrieved evidence and page-level citations; abstain when evidence is insufficient.
4. **Evaluate:** compare retrieval and answer quality with human-reviewed questions, gold evidence passages, citation checks, and clinical expert review.
5. **Fine-tune (optional):** use QLoRA/SFT only with curated, de-identified, rights-cleared, reviewer-approved instruction examples. Keep the RAG corpus separate from the SFT dataset.

## Important rights, privacy, and safety conditions

- The medical books named in the source folder may be copyrighted. A filename containing `libgen` is a red flag requiring rights review, not proof of redistribution permission.
- Do not commit PDFs, extracted full text, page/chunk datasets, embeddings derived from restricted books, or derivative training data without explicit permission or a license allowing redistribution and model training.
- Publicly publish only material with verified public-domain/open-license status or explicit redistribution permission. Keep evidence of the license/permission in a private rights register.
- Do not upload identifiable patient records, private clinical data, secrets, API keys, Hugging Face tokens, or Drive credentials.
- Colab is a hosted environment. Use only data approved for that processing environment.
- This project explains source documents; it is not a diagnostic, prescribing, triage, or treatment system.

See [DATA_AND_RIGHTS_POLICY.md](DATA_AND_RIGHTS_POLICY.md) and each subproject README before use.

## Current status

This repository is a research starter, not a clinically validated medical device. Validate extraction, retrieval, citations, factual accuracy, German readability, privacy, and clinical safety before any real-world use.
