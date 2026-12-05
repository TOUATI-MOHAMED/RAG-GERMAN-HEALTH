# Repository contents manifest

This public repository contains the reproducible code and notebook workflows only.

| Area | Included content | Source PDFs or extracted corpus? |
|---|---|---:|
| Root | README, Git ignore rules, data-rights policy, CI workflow | No |
| `MedPDF-Erklart/` | Python modules, CLI scripts, Streamlit app, tests, technical Markdown docs, Colab audit and quickstart notebooks | No |
| `GERMAN-HEALTH-PREPROCESSING/` | Colab preprocessing and rights-review notebooks, data dictionary, release checklist, rights template | No |
| `MedPDF-Erklart-Training/` | QLoRA Colab notebook, SFT schema/template, training instructions | No |

## Deliberately excluded

- Original healthcare PDF books
- Extracted document text, page JSONL and chunk JSONL
- Images/tables extracted from source books
- Embeddings and vector indexes
- Rights-uncleared Hugging Face release files
- Patient data, API tokens, secrets and Drive credentials
- Fine-tuned checkpoints and adapters

See `DATA_AND_RIGHTS_POLICY.md` for the release conditions.
