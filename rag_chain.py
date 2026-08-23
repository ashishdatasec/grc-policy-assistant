from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_chroma import Chroma

load_dotenv()

print("Step 1: Connecting to ChromaDB...")

embeddings_model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

vectorstore = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings_model
)

print("Step 2: Setting up the chat model...")
llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash")

# Ask a question
query = "What is the reimbursement policy for devices?"

print(f"\nStep 3: Retrieving relevant chunks for: '{query}'")
results = vectorstore.similarity_search(query, k=3)

# Combine the retrieved chunks into one block of text
context = "\n\n".join([doc.page_content for doc in results])

print("Step 4: Building the prompt...")
prompt = f"""You are a helpful policy assistant. Answer the question based only on the context below. 
If the answer isn't in the context, say you don't know.

Context:
{context}

Question: {query}

Answer:"""

print("Step 5: Asking Gemini...")
response = llm.invoke(prompt)

print("\n--- FINAL ANSWER ---")
print(response.content)