import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

from pdf_parser import extract_text_from_pdf, extract_sections
from scoring_engine import grammar_score, structure_score
from embedding_engine import novelty_score
from journal_model import predict_journal_area


# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="Research Paper Quality Analyzer",
    layout="wide"
)

# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.title("📘 Research Paper Quality Analysis System")
st.caption(
    "Analyze research papers for quality, novelty, structure, and journal suitability using AI & ML."
)
st.divider()

# -------------------------------------------------
# PDF UPLOAD
# -------------------------------------------------
uploaded = st.file_uploader(
    "📄 Upload Research Paper (PDF)",
    type="pdf"
)

# -------------------------------------------------
# MAIN LOGIC
# -------------------------------------------------
if uploaded:

    # ---------- PDF PROCESSING ----------
    text = extract_text_from_pdf(uploaded)
    sections = extract_sections(text)

    # ---------- SCORING ----------
    grammar = grammar_score(text)
    structure = structure_score(sections)
    novelty = novelty_score(text)  # 0–1 range

    # ---------- TOP METRICS ----------
    st.subheader("📊 Overall Quality Scores")

    c1, c2, c3 = st.columns(3)
    c1.metric("📝 Grammar Quality", f"{grammar:.2f} / 100")
    c2.metric("📐 Structure Completeness", f"{structure:.2f} %")
    c3.metric("🧠 Novelty Score", f"{novelty:.2f}")

    st.divider()

    # -------------------------------------------------
    # BAR CHART – SCORE DISTRIBUTION
    # -------------------------------------------------
    st.subheader("📈 Score Distribution")

    labels = ["Grammar", "Structure", "Novelty"]
    scores = [grammar, structure, novelty * 100]

    fig1, ax1 = plt.subplots()
    ax1.bar(labels, scores)
    ax1.set_ylim(0, 100)
    ax1.set_ylabel("Score")
    ax1.set_title("Quality Metric Comparison")

    st.pyplot(fig1)

    # -------------------------------------------------
    # PIE CHART – STRENGTH VS IMPROVEMENT
    # -------------------------------------------------
    st.subheader("🧩 Paper Strength Composition")

    improvement = max(0, 100 - (grammar + structure) / 2)

    pie_labels = [
        "Language Quality",
        "Structural Quality",
        "Needs Improvement"
    ]
    pie_values = [grammar, structure, improvement]

    fig2, ax2 = plt.subplots()
    ax2.pie(
        pie_values,
        labels=pie_labels,
        autopct="%1.1f%%",
        startangle=90
    )
    ax2.axis("equal")

    st.pyplot(fig2)

    # -------------------------------------------------
    # SECTION COMPLETENESS
    # -------------------------------------------------
    st.subheader("📂 Research Structure Analysis")

    required_sections = [
        "abstract",
        "introduction",
        "methodology",
        "results",
        "conclusion"
    ]

    presence = [1 if s in sections else 0 for s in required_sections]

    fig3, ax3 = plt.subplots()
    ax3.bar(required_sections, presence)
    ax3.set_ylim(0, 1.2)
    ax3.set_ylabel("Present (1 = Yes)")
    ax3.set_title("Mandatory Section Availability")

    st.pyplot(fig3)

    # -------------------------------------------------
    # AI INSIGHTS
    # -------------------------------------------------
    st.subheader("🧠 AI-Based Insights")

    if grammar < 60:
        st.warning("❗ Grammar quality is low. Proofreading is recommended.")
    else:
        st.success("✅ Grammar quality is acceptable.")

    if structure < 80:
        st.warning("❗ Some standard research sections are missing.")
    else:
        st.success("✅ Paper follows standard research structure.")

    if novelty < 0.4:
        st.warning("❗ Low novelty detected. Paper is similar to existing literature.")
    else:
        st.success("✅ Paper demonstrates good novelty.")

    # -------------------------------------------------
    # JOURNAL RECOMMENDATION
    # -------------------------------------------------
    st.subheader("📚 Journal Suitability Prediction")

    st.caption(
        "Prediction based on trained ML model using real journal metrics."
    )

    # Demo-level numeric features (can be auto-derived later)
    demo_metrics = [
        20,    # SJR-index
        30,    # CiteScore
        50,    # H-index
        200,   # Total Docs
        3000,  # Total Cites (3y)
        10     # Cites/Doc (2y)
    ]

    predicted_area = predict_journal_area(demo_metrics)

    st.info(
        f"📰 Recommended Research Domain / Journal Category: **{predicted_area}**"
    )

    # -------------------------------------------------
    # FINAL READINESS SCORE
    # -------------------------------------------------
    st.subheader("✅ Publication Readiness Summary")

    final_score = round(
        (grammar + structure + novelty * 100) / 3, 2
    )

    st.progress(final_score / 100)
    st.write(f"### Overall Readiness Score: **{final_score}%**")

else:
    st.info("👆 Upload a research paper PDF to begin analysis.")
