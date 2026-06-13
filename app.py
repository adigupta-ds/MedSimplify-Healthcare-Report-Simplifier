import streamlit as st
from utils import simplify_report
from langchain_community.document_loaders import PyPDFLoader
import tempfile

st.set_page_config(page_title="Healthcare Report Simplifier")

st.title("🏥 Healthcare Report Simplifier")
st.write("Upload a medical report PDF to get a simplified explanation.")

# Upload PDF
uploaded_file = st.file_uploader("Upload Medical Report (PDF)", type=["pdf"])

if uploaded_file is not None:
    st.success("File uploaded successfully ✅")

    # Save file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.read())
        file_path = tmp_file.name

    try:
        # Load PDF
        loader = PyPDFLoader(file_path)
        pages = loader.load()

        # Extract text
        full_text = " ".join([page.page_content for page in pages])

        # Debug info
        st.write("📄 Extracted text length:", len(full_text))

        # Show preview
        with st.expander("Preview extracted text"):
            st.write(full_text[:1000])

        # Handle empty PDF
        if len(full_text.strip()) == 0:
            st.error("❌ Could not extract text from PDF")
        else:
            # Limit text for small model
            full_text = full_text[:2000]

            if st.button("Simplify Report"):
                with st.spinner("Analyzing report..."):
                    try:
                        result = simplify_report(full_text)

                        st.subheader("📝 Simplified Report")
                        st.write(result)

                    except Exception as e:
                        st.error(f"Error during processing: {e}")

    except Exception as e:
        st.error(f"Error reading PDF: {e}")