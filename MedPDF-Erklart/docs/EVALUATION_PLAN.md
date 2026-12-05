# Evaluation Plan

A credible RAG study needs a manually reviewed evaluation set. Model-generated answers must not be treated as gold labels.

## 1. Document sample
Include native PDFs, scanned pages, multi-column layouts, tables, abbreviations, clinical negations and diverse document types. Record document type, page count, scan/native status, and reviewer-approved subset. Avoid unnecessary personal data.

## 2. Question-evidence set
For each question, record:
- question ID and anonymized document ID
- German question
- gold evidence page(s)
- short, manually checked evidence span
- expected grounded answer
- question type (definition, lookup, summary, comparison, unanswerable)
- safety label and reviewer status

The notebook provides a blank template; it does not create expert labels automatically.

## 3. Baselines
Compare no-RAG LLM, dense-only RAG, BM25-only, Hybrid RAG with RRF, Hybrid plus reranking, and the proposed evidence-verification pipeline.

## 4. Retrieval metrics
- Recall@k: whether a gold passage appears in top-k
- MRR: reciprocal rank of first relevant passage
- nDCG@k: ranking quality with graded relevance
- Citation accuracy: whether cited pages match the gold evidence

## 5. Answer metrics
Human-review factual correctness, evidence faithfulness, completeness, citation precision/recall, German readability, numerical/unit preservation, uncertainty and unsafe recommendation rate.

## 6. Reviewer process
Use two independent reviewers for a meaningful subset and adjudicate disagreements. Report reviewer qualifications and agreement where appropriate.

## 7. Ablations
Remove BM25, remove dense retrieval, vary chunk size/overlap, compare embedding models, evaluate OCR, compare generators with identical retrieved context, and test evidence-verification rules.

## 8. Reporting
Report corpus size, question counts, data rights, model versions, hardware, retrieval parameters, review protocol, limitations and failure cases. No single accuracy figure is meaningful without a task definition.
