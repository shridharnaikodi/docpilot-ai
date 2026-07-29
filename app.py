import streamlit as st

from src.ai import summarize_document
from src.extractor import (
    extract_pdf,
    extract_docx,
    extract_txt
)

st.set_page_config(
    page_title="DocPilot AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 DocPilot AI")
st.subheader("AI Powered Document Automation")

st.sidebar.header("Upload Document")

uploaded_file = st.sidebar.file_uploader(
    "Choose a file",
    type=["pdf", "docx", "txt"]
)

if uploaded_file is not None:

    st.success("File Uploaded Successfully!")

    file_name = uploaded_file.name

    st.write("## File Information")

    st.write("File Name:", uploaded_file.name)
    st.write("File Type:", uploaded_file.type)
    st.write("File Size:", uploaded_file.size, "bytes")

    if file_name.endswith(".pdf"):

        text = extract_pdf(uploaded_file)

    elif file_name.endswith(".docx"):

        text = extract_docx(uploaded_file)

    else:

        text = extract_txt(uploaded_file)

    st.markdown("---")

    st.subheader("Extracted Text")
    
    with st.expander("View Extracted Text"):
        st.write(text)

    st.subheader("AI Summary")

    summary = summarize_document(text)

    st.write(summary)

    st.text_area(
        "Document Content",
        text,
        height=300
    )

else:

    st.info("Please upload a document.")