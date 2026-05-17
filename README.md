# RAG Knowledge Bot

A local AI-powered chatbot that lets you upload any PDF and ask questions about it — runs 100% on your laptop with no API costs.

## What it does

- Upload any PDF document
- Ask questions about the content in plain English
- Get accurate answers with source page references
- Everything runs locally — no data sent to the cloud

## Tech Stack

| Tool | Purpose |
|---|---|
| Streamlit | Web UI |
| LangChain | RAG framework |
| Ollama + LLaMA 3.2 | Local LLM |
| ChromaDB | Vector database |
| SentenceTransformers | Text embeddings |
| PyMuPDF | PDF loading |

## How to Run

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/rag-knowledge-bot.git
cd rag-knowledge-bot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Install Ollama and pull the model
Download Ollama from https://ollama.com and run:
```bash
ollama pull llama3.2
```

### 4. Run the app
```bash
streamlit run app.py
```

### 5. Open in browser
Go to http://localhost:8501, upload a PDF and start asking questions!

## Project Structure
rag-knowledge-bot/
│
├── app.py              # Streamlit UI
├── rag_pipeline.py     # Core RAG logic
├── requirements.txt    # Dependencies
└── .gitignore          # Git ignore rules

## Future Improvements
- Support for Word and text files
- Chat history
- Multiple PDF uploads
- Cloud deployment