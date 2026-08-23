
print("Step 1: Starting script...")

import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings

print("Step 2: Imports done")

load_dotenv()
print("Step 3: API key loaded")

loader = PyPDFLoader("sample_policy.pdf")
documents = loader.load()
print("Step 4: PDF loaded")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)
docs = text_splitter.split_documents(documents)
print(f"Step 5: Chunks created: {len(docs)}")

embeddings_model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
print("Step 6: Embedding model set up")

print("Step 7: Generating embeddings for all chunks...")

all_texts = [chunk.page_content for chunk in docs]
all_vectors = embeddings_model.embed_documents(all_texts)

print(f"Step 8: Done! Generated {len(all_vectors)} embeddings")
print(f"Each embedding has {len(all_vectors[0])} numbers")
print(f"\nExample - first 5 numbers of Chunk 1's embedding:")
print(all_vectors[0][:5])
print(f"\nExample - first 5 numbers of Chunk 2's embedding:")
print(all_vectors[1][:5])