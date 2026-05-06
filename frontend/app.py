import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="DocIntel", page_icon="📄", layout="wide")

st.title("📄 DocIntel — Free Local RAG System")
st.markdown("### Developed by **Mahira Banu**")
st.markdown(
    "[🌐 Portfolio](https://mahirabanu.website) | "
    "[💻 GitHub](https://github.com/mahira-code) | "
    "[🔗 LinkedIn](https://www.linkedin.com/in/mahira-banu)"
)

st.divider()

st.subheader("1. Upload PDF")

uploaded_file = st.file_uploader("Upload a PDF document", type=["pdf"])

if uploaded_file is not None:
    if st.button("Ingest Document"):
        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
        response = requests.post(f"{API_URL}/ingest", files=files)

        if response.status_code == 200:
            st.success("Document ingested successfully")
            st.json(response.json())
        else:
            st.error("Failed to ingest document")
            st.text(response.text)

st.divider()

st.subheader("2. Ask Questions")

question = st.text_input("Ask a question about your uploaded document")

if st.button("Get Answer"):
    if not question:
        st.warning("Please enter a question.")
    else:
        response = requests.post(
            f"{API_URL}/query",
            json={"question": question}
        )

        if response.status_code == 200:
            result = response.json()

            st.subheader("Answer")
            st.write(result["answer"])

            st.subheader("Source Chunks")
            for i, source in enumerate(result["sources"], start=1):
                with st.expander(f"Source Chunk {i}"):
                    st.write(source)
        else:
            st.error("Query failed")
            st.text(response.text)

st.divider()

st.markdown(
    """
    ---
    👩‍💻 Developed by **Mahira Banu**  
    🌐 Portfolio: https://mahirabanu.website  
    💻 GitHub: https://github.com/mahira-code  
    🔗 LinkedIn: https://www.linkedin.com/in/mahira-banu  
    """
)