from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

print("Step 1: Loading regulatory document...")
loader = PyPDFLoader("sample_regulatory_update.pdf")
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)
docs = text_splitter.split_documents(documents)
print(f"Step 2: Created {len(docs)} chunks")

# Tag every chunk with a "source_type" so we can tell it apart from policy chunks later
for doc in docs:
    doc.metadata["source_type"] = "regulation"
    doc.metadata["source_name"] = "DPDP Circular 2026/014"

print("Step 3: Tagged chunks with metadata")

embeddings_model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

print("Step 4: Storing in ChromaDB (same database as the policy)...")
vectorstore = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings_model
)
vectorstore.add_documents(docs)

print("Step 5: Done!")
print(f"\nTotal items in database now: {vectorstore._collection.count()}")