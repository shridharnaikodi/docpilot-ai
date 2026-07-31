import streamlit as st

# Import your functions
from src.ai import summarize_document
from src.extractor import (
    extract_pdf,
    extract_docx,
    extract_txt,
)

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="DocPilot AI",
    page_icon="🤖",
    layout="wide"
)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.title("🤖 DocPilot AI")
st.subheader("AI-Powered Document Automation Assistant")

st.markdown(
    """
Upload a document and let AI summarize it for you.
"""
)

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

uploaded_file = st.sidebar.file_uploader(
    "📄 Upload Document",
    type=["pdf", "docx", "txt"]
)

# ---------------------------------------------------
# MAIN APP
# ---------------------------------------------------

if uploaded_file is not None:

    file_name = uploaded_file.name.lower()

    try:

        # -------------------------
        # Extract Text
        # -------------------------

        if file_name.endswith(".pdf"):
            text = extract_pdf(uploaded_file)

        elif file_name.endswith(".docx"):
            text = extract_docx(uploaded_file)

        elif file_name.endswith(".txt"):
            text = extract_txt(uploaded_file)

        else:
            st.error("Unsupported file type.")
            st.stop()

        # -------------------------
        # Generate Summary
        # -------------------------

        with st.spinner("🤖 Generating AI Summary..."):

            summary = summarize_document(text)

        st.success("✅ Summary Generated Successfully!")

        # -------------------------
        # Tabs
        # -------------------------

        tab1, tab2 = st.tabs(
            [
                "📄 Extracted Text",
                "🤖 AI Summary",
            ]
        )

        # -------------------------
        # Extracted Text
        # -------------------------

        with tab1:

            st.subheader("Extracted Text")

            st.text_area(
                "Document Content",
                value=text,
                height=450,
            )

        # -------------------------
        # Summary
        # -------------------------

        with tab2:

            st.subheader("AI Summary")

            st.text_area(
                "Summary",
                value=summary,
                height=350,
            )

            st.download_button(
                label="📥 Download Summary",
                data=summary,
                file_name="summary.txt",
                mime="text/plain",
            )

    except Exception as e:

        st.error(f"❌ {e}")

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

else:

    st.info("👈 Upload a PDF, DOCX, or TXT document to begin.")