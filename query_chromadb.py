from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

print("Step 1: Connecting to existing ChromaDB...")

embeddings_model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

vectorstore = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings_model
)

print("Step 2: Connected!")

# Ask a question
query = "What is the reimbursement policy for devices?"

print(f"\nStep 3: Searching for chunks relevant to: '{query}'")

results = vectorstore.similarity_search(query, k=3)

print(f"\nStep 4: Found {len(results)} relevant chunks:\n")

for i, doc in enumerate(results):
    print(f"--- Result {i+1} ---")
    print(doc.page_content)
    print()