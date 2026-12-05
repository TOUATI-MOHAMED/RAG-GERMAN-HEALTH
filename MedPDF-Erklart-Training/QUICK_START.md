# Quick start

1. Open `notebooks/MedPDF-Erklart_QLoRA_Training.ipynb` in Colab.
2. Select a GPU runtime and mount Google Drive.
3. Populate the SFT file only with rights-cleared, de-identified and clinician-reviewed examples.
4. Run the notebook's validation cell before training.
5. Train a LoRA adapter and save checkpoints to Drive.
6. Compare base+RAG and adapter+same-RAG-context on a fixed held-out test set.

Hugging Face upload and publication are disabled by default. See the project-level data policy.
