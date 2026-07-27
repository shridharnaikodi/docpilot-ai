import streamlit as st

st.set_page_config(
    page_title="DocPilot AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 DocPilot AI")
st.subheader("Intelligent Document Automation Assistant")

st.markdown("""
Welcome to DocPilot AI!

This application will help you:

- Upload documents
- Read document contents
- Generate AI summaries
- Classify documents
- Extract important information
- Draft professional replies
""")

st.success("Project setup completed successfully! 🎉")
