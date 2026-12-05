from __future__ import annotations

import streamlit as st
from medpdf.config import get_settings
from medpdf.retrieval import HybridRetriever
from medpdf.llm import generate_answer

st.set_page_config(page_title="MedPDF-Erklärt", page_icon="📄", layout="wide")
st.title("MedPDF-Erklärt")
st.caption("German healthcare PDF explanation research prototype — evidence-grounded, not a diagnostic tool")
settings = get_settings()


@st.cache_resource(show_spinner="Loading retrieval index and embedding model...")
def load_retriever(index_dir: str):
    return HybridRetriever(index_dir)


index_dir = settings.artifacts_dir / "index"
if not (index_dir / "index_meta.json").exists():
    st.error("No search index found. Run notebooks 01–03 first.")
    st.stop()

with st.sidebar:
    st.header("Configuration")
    st.write(f"PDF folder: `{settings.pdf_root}`")
    st.write(f"Embedding: `{settings.embedding_model}`")
    providers = ["none", "transformers"]
    provider = st.selectbox("Answer engine", providers, index=0)
    top_k = st.slider("Evidence passages", min_value=2, max_value=10, value=settings.top_k)
    st.caption("Use 'none' to inspect retrieved evidence without generating an explanation.")

retriever = load_retriever(str(index_dir))
question = st.text_area(
    "Ihre Frage zum PDF-Korpus / Your question",
    placeholder="Was bedeutet der im Dokument genannte medizinische Begriff?",
    height=100,
)

if st.button("Erklärung erstellen / Explain", type="primary", disabled=not question.strip()):
    with st.spinner("Searching documents and preparing evidence..."):
        hits = retriever.search(question, top_k=top_k)
        try:
            answer = generate_answer(question, hits, provider=provider, hf_model=settings.hf_model)
        except Exception as exc:
            st.error(f"Answer generation failed: {exc}")
            st.stop()
    st.subheader("Erklärung")
    st.write(answer)
    st.subheader("Quellen / Retrieved evidence")
    if not hits:
        st.warning("No relevant text retrieved. Check PDF extraction or rephrase the question.")
    for hit in hits:
        with st.expander(f"{hit['source']} — Seite {hit['page']} (RRF {hit['rrf_score']:.4f})"):
            st.write(hit["text"])
            if hit.get("ocr_used"):
                st.caption("OCR was used for this page.")

st.divider()
st.caption("Research prototype only. It does not diagnose, prescribe, or replace a qualified healthcare professional.")
