import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

print("Step 1: Loading and chunking document...")
loader = PyPDFLoader("sample_policy.pdf")
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)
docs = text_splitter.split_documents(documents)
print(f"Step 2: Created {len(docs)} chunks")

embeddings_model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
print("Step 3: Embedding model ready")

print("Step 4: Storing chunks in ChromaDB (this calls Gemini for each chunk)...")
vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embeddings_model,
    persist_directory="./chroma_db"
)
print("Step 5: Successfully stored in ChromaDB!")

print(f"\nTotal items in database: {vectorstore._collection.count()}")