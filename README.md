# GRC Policy Assistant

**Learning project, built with AI assistance.**

**Live demo:** https://grc-policy-assistant-e8cniljod8nxkn5bahay8y.streamlit.app

An AI-powered compliance gap analysis tool that compares company policies against regulatory requirements using RAG (Retrieval-Augmented Generation).

## Features
- Upload company policy and regulatory documents (PDF)
- Automatic chunking, embedding, and vector storage using ChromaDB
- Multi-topic compliance gap analysis across 5 key areas:
  - Password and authentication requirements
  - Data retention policy
  - Data breach notification timeline
  - Access control and least privilege
  - Data subject consent requirements
- Downloadable PDF compliance gap report

## Tech Stack
- Python, Streamlit
- LangChain, ChromaDB
- Google Gemini API (embeddings + LLM)
- fpdf2 (PDF report generation)

## Setup
1. Clone the repo
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # Mac or Linux
   pip install -r requirements.txt
   ```
3. Add your Gemini API key to a `.env` file:
   ```
   GOOGLE_API_KEY=your_key_here
   ```
4. Run the app:
   ```bash
   streamlit run app.py
   ```

## How It Works
1. Upload a company policy PDF and a regulatory document PDF
2. The app chunks and embeds both documents into ChromaDB
3. For each compliance topic, it retrieves relevant sections from both documents
4. An LLM compares them and identifies specific gaps
5. Results are displayed in-app and can be exported as a PDF report
