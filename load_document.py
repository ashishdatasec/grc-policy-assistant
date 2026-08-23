from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Load the PDF
loader = PyPDFLoader("sample_policy.pdf")
documents = loader.load()

print(f"Total pages loaded: {len(documents)}")

# Split into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)
docs = text_splitter.split_documents(documents)

print(f"\nTotal chunks created: {len(docs)}")

for i, chunk in enumerate(docs[:3]):
    print(f"\n--- Chunk {i+1} ---")
    print(chunk.page_content)