# Data, copyright, privacy and model-training policy

This repository is public. Only code, notebooks, generic templates, synthetic examples, and documentation are included.

## Source PDF collection

The Google Drive source folder is external/private and is not mirrored here. The collection includes named medical books and at least one filename containing `libgen`. Their redistribution status has not been established. Therefore no PDF or extracted book text is published in this repository.

## Allowed publication workflow

A document may be included in a public dataset only after all of the following are verified and recorded:
1. The exact document identity and source are known.
2. A public-domain status, open license, or explicit redistribution permission is documented.
3. The permission covers the intended format and redistribution destination.
4. If used for model training, the permission also covers that use (or the relevant legal basis has been independently established).
5. The file contains no personal or patient-identifiable information, or it has been appropriately de-identified with approval.

Do not infer permission from access to a PDF, a library download, or a filename.

## Training data

QLoRA/SFT examples should be independently curated, de-identified, and reviewed. Prefer clinician-authored or clinician-approved explanations based on sources that may lawfully be used for this purpose. Keep source provenance and rights evidence with every example. Do not use restricted full-text book extracts as training examples.

## GitHub exclusion rules

The root `.gitignore` excludes PDFs, raw/extracted text, page/chunk JSONL, embeddings, vector indexes, model checkpoints, adapters, secrets, and local artifacts. Re-check the staged files before every commit.

## Healthcare safety

The application must distinguish (a) what the source document explicitly says, (b) general explanation of terminology, and (c) information that cannot be inferred. It must cite source pages and abstain when evidence is insufficient. It must not diagnose, prescribe, recommend medication changes, or replace professional care.
