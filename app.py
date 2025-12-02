import streamlit as st
from io import StringIO

# ------------- Mock AI functions (replace later with real LLM calls) -------------

def mock_ai_explain(text: str) -> str:
    """
    Very simple placeholder 'AI explanation'.
    In real app, you’d call an LLM (via LangChain, OpenAI, etc.).
    """
    if not text.strip():
        return "No content detected in the document."

    return (
        "Here’s a simplified explanation of your document:\n\n"
        "- This document appears to be a form or official letter.\n"
        "- Read each section carefully and fill in only accurate information.\n"
        "- Make sure mandatory fields (like name, date, ID details) are complete.\n"
        "- Double-check signatures, dates, and attached documents.\n\n"
        "Note: This is a demo explanation. In the full version, AI would give a\n"
        "section-by-section breakdown in very simple language."
    )


def mock_checklist(text: str):
    """
    Returns a basic checklist based on generic form patterns.
    """
    checklist = [
        "Check that your name and contact details are entered correctly.",
        "Verify your ID/passport number matches your official document.",
        "Attach all required supporting documents (ID, proof of address, etc.).",
        "Review dates, signatures, and any declaration statements.",
        "Make sure there are no blank mandatory fields before submission."
    ]

    # You could customize based on keywords in text in future
    return checklist


# ----------------------------- Streamlit UI --------------------------------------

st.set_page_config(
    page_title="ContextAid – AI Help for Forms",
    page_icon="🧾",
    layout="wide",
)

st.title("🧾 ContextAid – AI-Powered Help for Forms & Bureaucracy")
st.write(
    "Upload a form or paste a confusing letter, and let ContextAid help you "
    "understand it in simple language."
)

# Sidebar info
with st.sidebar:
    st.header("About ContextAid")
    st.markdown(
        """
**Problem it solves:**
People struggle with complex forms like:
- Visa forms  
- Tax documents  
- Health insurance claims  
- Government letters  

**Core Features (MVP):**
- Upload a PDF/image or paste text  
- AI explains each section in plain language  
- Step-by-step interactive checklist  
- Data privacy: documents are not stored permanently  
        """
    )
    st.info("This is an MVP demo. AI logic is currently mocked for safety & simplicity.")

st.markdown("### 1️⃣ Choose Input Type")

input_mode = st.radio(
    "How would you like to provide your document?",
    ["Upload PDF or Image", "Paste Text"],
    horizontal=True,
)

uploaded_file = None
raw_text = ""

if input_mode == "Upload PDF or Image":
    uploaded_file = st.file_uploader(
        "Upload a form (PDF or Image). For demo, we won't store your file.",
        type=["pdf", "png", "jpg", "jpeg"],
    )

    if uploaded_file is not None:
        st.success(f"Uploaded: **{uploaded_file.name}**")
        # For now, we won't do actual OCR/PDF parsing in this mock
        st.warning(
            "In this MVP demo, the AI explanation is generic.\n\n"
            "In the full version, the app would extract text from your PDF/image "
            "using OCR and analyze it with an LLM."
        )
        # We just pretend we extracted text
        raw_text = "Sample extracted text from your uploaded document."

else:  # Paste Text
    raw_text = st.text_area(
        "Paste your form text or letter here:",
        height=200,
        placeholder="Paste the contents of a visa form, tax notice, insurance letter, etc...",
    )

st.markdown("### 2️⃣ Generate Explanation & Checklist")

if st.button("✨ Explain My Document"):
    if not raw_text.strip():
        st.error("Please upload a document or paste some text first.")
    else:
        with st.spinner("Analyzing your document with AI..."):
            explanation = mock_ai_explain(raw_text)
            checklist = mock_checklist(raw_text)

        st.subheader("🧠 Plain-Language Explanation")
        st.write(explanation)

        st.subheader("✅ Step-by-Step Checklist")
        for i, item in enumerate(checklist, start=1):
            st.checkbox(f"{i}. {item}", value=False)

        st.info(
            "This is a demo of the UI and flow. In production, AI would provide a detailed, "
            "section-by-section explanation based on your actual document."
        )

st.markdown("---")
st.caption("ContextAid MVP • Built with Streamlit")
