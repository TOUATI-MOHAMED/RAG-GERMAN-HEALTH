# RAG-GERMAN-HEALTH

Colab-first research workspace for **MedPDF-Erklärt**, a German-language healthcare PDF explanation system built around document processing, evidence-grounded Hybrid RAG, evaluation, and optional QLoRA instruction fine-tuning.

> **Data notice:** This public repository contains code, notebooks, templates, and documentation only. It does not contain the source medical books/PDFs, extracted book text, page/chunk JSONL, embeddings, vector indexes, patient records, model checkpoints, or trained adapters. Do not add these materials unless you have verified the relevant rights and privacy basis.

## Repository layout

- `MedPDF-Erklart/` — Python package, scripts, Streamlit demo, tests, architecture/evaluation/safety docs, and Colab notebooks.
- `GERMAN-HEALTH-PREPROCESSING/` — Colab preprocessing notebook for inventory, extraction, OCR, page-aware chunking, provisional topic indexing, rights review, and export gating.
- `MedPDF-Erklart-Training/` — guarded QLoRA/SFT notebook, JSONL template and training instructions.
- `DATA_AND_RIGHTS_POLICY.md` — public dataset, copyright, privacy and model-training conditions.
- `.gitignore` — excludes source PDFs, extracted corpus, indexes, checkpoints and secrets.
- `.github/workflows/ci.yml` — Python and notebook validation.

## Open directly in Google Colab

| Purpose | Notebook |
|---|---|
| Audit Google Drive and MedPDF project | [00 Drive project audit](https://colab.research.google.com/github/TOUATI-MOHAMED/RAG-GERMAN-HEALTH/blob/main/MedPDF-Erklart/notebooks/00_drive_project_audit.ipynb) |
| Install/verify project, preprocess a pilot, build Hybrid RAG and retrieve evidence | [Colab Drive quickstart](https://colab.research.google.com/github/TOUATI-MOHAMED/RAG-GERMAN-HEALTH/blob/main/MedPDF-Erklart/notebooks/00_colab_drive_quickstart.ipynb) |
| Build the German healthcare pre-dataset | [PDF preprocessing](https://colab.research.google.com/github/TOUATI-MOHAMED/RAG-GERMAN-HEALTH/blob/main/GERMAN-HEALTH-PREPROCESSING/notebooks/01_build_pre_dataset_colab.ipynb) |
| Rights review and release filtering | [Rights review / HF export gate](https://colab.research.google.com/github/TOUATI-MOHAMED/RAG-GERMAN-HEALTH/blob/main/GERMAN-HEALTH-PREPROCESSING/notebooks/02_rights_review_and_hf_export.ipynb) |
| Optional German explanation-style fine-tuning | [QLoRA training](https://colab.research.google.com/github/TOUATI-MOHAMED/RAG-GERMAN-HEALTH/blob/main/MedPDF-Erklart-Training/notebooks/MedPDF-Erklart_QLoRA_Training.ipynb) |

The notebooks mount Drive only after you authorize the Google account in your own Colab session. This GitHub repository does not have access to your Drive.

## Google Drive layout expected by notebooks

```text
My Drive/
└── RAG-GERMAN-HEALTH/
    ├── German-Books-Dataset-for-Healthcare/   # private source PDFs
    ├── MedPDF-Erklart/                        # project code and private artifacts
    └── GERMAN-HEALTH-PREPROCESSING/           # private preprocessing outputs
```

The notebooks recognize the alternate source folder spelling `German Books Dataset for Healthcare` where documented. If both variants exist, select the intended one rather than silently processing both.

## Suggested workflow

1. **Audit:** run the Drive audit notebook and confirm the PDF source folder and project package.
2. **Preprocess:** start with three PDFs; create a private inventory, page JSONL and page-aware chunks.
3. **Review:** inspect extraction quality, OCR, page provenance, provisional topic labels and rights status.
4. **Index:** create multilingual embeddings and combine dense retrieval with BM25 using Reciprocal Rank Fusion.
5. **Explain:** generate German explanations with page citations; use retrieval-only mode first and abstain when evidence is insufficient.
6. **Evaluate:** measure Recall@K, MRR, citation accuracy, factual support, German readability and safe abstention using human-reviewed evidence.
7. **Fine-tune (optional):** use QLoRA/SFT only with curated, de-identified, rights-cleared, clinician-reviewed examples. RAG remains the evidence source.

## Important rights, privacy, and safety conditions

- The medical books in the Drive source folder may be copyrighted. A filename containing `libgen` is a red flag requiring rights review, not proof of redistribution permission.
- Do not commit PDFs, extracted full text, page/chunk datasets, images/tables, embeddings derived from restricted books, or derivative training data without explicit permission or a license allowing the intended redistribution/training use.
- A private Hugging Face repository is not a substitute for redistribution permission.
- Do not upload identifiable patient records, private clinical data, secrets, API keys, Hugging Face tokens, or Drive credentials.
- Colab is a hosted environment. Use only data approved for that processing environment.
- This project explains source documents; it is not a diagnostic, prescribing, triage, or treatment system.

See [DATA_AND_RIGHTS_POLICY.md](DATA_AND_RIGHTS_POLICY.md) and each subproject README before use.

## Current status

This is a research starter, not a clinically validated medical device. Validate extraction, retrieval, citations, factual accuracy, German readability, privacy and clinical safety before real-world use.
