import streamlit as st
import os
from rag_pipeline import load_and_index_pdf, get_qa_chain

st.set_page_config(page_title="RAG Knowledge Bot", page_icon="🤖")
st.title("🤖 RAG Knowledge Bot")
st.write("Upload a PDF and ask questions about it!")

# Upload PDF
uploaded_file = st.file_uploader("Upload your PDF", type=["pdf"])

if uploaded_file is not None:
    # Save uploaded file temporarily
    pdf_path = f"temp_{uploaded_file.name}"
    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("✅ PDF uploaded! Indexing... please wait.")

    # Index the PDF
    with st.spinner("Reading and indexing your PDF..."):
        vectorstore = load_and_index_pdf(pdf_path)
        qa_chain = get_qa_chain(vectorstore)

    st.success("✅ Ready! Ask your questions below.")

    # Chat interface
    question = st.text_input("Ask a question about your PDF:")

    if question:
        with st.spinner("Thinking..."):
            result = qa_chain({"query": question})
            st.write("### 💬 Answer")
            st.write(result["result"])

            # Show sources
            st.write("### 📄 Sources")
            for doc in result["source_documents"]:
                st.info(f"Page {doc.metadata['page'] + 1}: {doc.page_content[:200]}...")

    # Cleanup temp file
    os.remove(pdf_path)