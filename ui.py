import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

# Page config
st.set_page_config(page_title="RAG QA System", page_icon="📄", layout="wide")

# Title
st.title("📄 AI Document Assistant")
st.markdown("Upload documents and ask questions intelligently.")

# Sidebar
st.sidebar.header("📁 Upload Document")

uploaded_file = st.sidebar.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file is not None:
    with st.spinner("Uploading and processing document..."):
        files = {"file": (uploaded_file.name, uploaded_file, "application/pdf")}
        response = requests.post(f"{API_URL}/upload", files=files)

        if response.status_code == 200:
            st.sidebar.success("✅ File uploaded successfully!")
        else:
            st.sidebar.error("❌ Upload failed")

# Main layout
col1, col2 = st.columns([2, 1])

# Query section
with col1:
    st.subheader("💬 Ask a Question")

    query = st.text_input("Enter your question:")

    if st.button("Ask AI"):
        if query:
            with st.spinner("Thinking..."):
                response = requests.post(
                    f"{API_URL}/query",
                    json={"query": query}
                )

                if response.status_code == 200:
                    data = response.json()

                    st.markdown("### 🧠 Answer")
                    st.success(data["answer"])

                    st.markdown("### 📚 Sources")
                    for src in data["sources"]:
                        st.write(f"- {src}")
                else:
                    st.error("Error getting response")

# Info panel
with col2:
    st.subheader("ℹ️ How it works")
    st.info("""
    1. Upload a PDF  
    2. System processes and stores embeddings  
    3. Ask questions  
    4. AI retrieves relevant info and answers  
    """)

    st.subheader("💡 Tips")
    st.warning("""
    - Ask specific questions  
    - Try "Explain..." for better answers  
    - Upload multiple documents for richer results  
    """)