# QLoRA training notes

The Colab notebook fine-tunes a QLoRA adapter on approved German instruction examples. The base model is not trained from scratch. Retrieval-Augmented Generation remains the factual evidence source.

## Data validation
Every record must have a source with an explicit redistribution/model-training permission evidence, `model_training_allowed=true`, and a review object with `review_status=approved`, `clinician_reviewed=true`, `deidentified=true`. The notebook fails closed when these conditions are not satisfied.

## Evaluation
Compare base+RAG against adapter+the exact same RAG context and held-out questions. Report factual support, citations, German readability, preservation of values/units/negations, uncertainty and abstention. Training loss alone is not a clinical metric.

## Publication
Do not upload adapters, source excerpts or question-answer data unless the source license/permission covers model training and the release. Do not upload patient-identifiable or confidential information.
