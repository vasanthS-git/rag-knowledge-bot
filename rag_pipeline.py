from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama

def load_and_index_pdf(pdf_path):
    # Load PDF
    loader = PyMuPDFLoader(pdf_path)
    documents = loader.load()

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(documents)

    # Create embeddings and store in ChromaDB
    embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    vectorstore = Chroma.from_documents(chunks, embeddings, persist_directory="chroma_db")

    return vectorstore

def get_qa_chain(vectorstore):
    llm = Ollama(model="llama3.2")
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    def qa_chain(inputs):
        question = inputs["query"]
        docs = retriever.invoke(question)
        context = "\n\n".join([doc.page_content for doc in docs])
        prompt = f"Use the following context to answer the question.\n\nContext:\n{context}\n\nQuestion: {question}\nAnswer:"
        answer = llm.invoke(prompt)
        return {"result": answer, "source_documents": docs}

    return qa_chain