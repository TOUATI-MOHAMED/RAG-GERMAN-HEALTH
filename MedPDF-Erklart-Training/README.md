# MedPDF-Erklärt — QLoRA/SFT training (Colab)

This folder contains a training notebook, schema templates and guidance for fine-tuning a German explanation style. Fine-tuning is optional; Hybrid RAG remains the factual grounding layer.

## Training data contract

Every JSONL row must include:
- unique example ID
- German question
- short rights-cleared context excerpt
- medically reviewed answer
- source document and page references
- rights evidence and explicit model-training permission
- review status, clinician review and de-identification flags

The draft template is not approved training data. The notebook must reject records unless all rights, review and de-identification conditions are satisfied.

## Recommended experiment

Compare:
1. Base model without RAG
2. Base model + identical Hybrid RAG context
3. QLoRA adapter + the same Hybrid RAG context

Use a held-out expert-reviewed evaluation set. Report accuracy/faithfulness, citation accuracy, German readability, numerical preservation, abstention quality, latency and training loss. A falling training loss does not establish clinical quality.

The training notebook uses a quantized base model and LoRA adapter. It does not train a foundation model from scratch.
