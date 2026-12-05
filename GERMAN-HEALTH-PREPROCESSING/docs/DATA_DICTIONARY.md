# Data Dictionary

## documents.jsonl
- document_id: stable identifier derived from file checksum
- filename: original PDF filename
- relative_path: path relative to source directory
- sha256: content checksum
- page_count: number of PDF pages
- title / author: PDF metadata when available
- extraction_status: inventory/extraction status
- candidate_topics: provisional multi-label topic suggestions
- rights_status: unknown, review_required, open_license, permission_granted, public_domain, restricted

## pages.jsonl
- document_id
- filename
- page: one-based PDF page number
- text: extracted text (private/local unless redistribution rights are verified)
- extraction_method: native_text or ocr
- char_count
- ocr_used

## chunks.jsonl
- chunk_id: stable unique ID
- document_id
- filename
- page_start / page_end (the baseline keeps chunks within one page)
- text
- char_count / approximate_token_count
- candidate_topics
- extraction_method
- rights_status

## pathology_index.csv
Maps document and chunk IDs to provisional topic labels with an optional review status. Labels are not clinical diagnoses and need human validation.
