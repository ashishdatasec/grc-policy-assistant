from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_chroma import Chroma

load_dotenv()

print("Step 1: Connecting to ChromaDB...")
embeddings_model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
vectorstore = Chroma(persist_directory="./chroma_db", embedding_function=embeddings_model)
llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash")

topics = [
    "password and authentication requirements",
    "remote wipe and consent",
    "data breach notification timeline",
    "data minimisation on personal devices",
    "employee right to disconnect corporate access"
]

all_results = []

for i, topic in enumerate(topics):
    print(f"Step 2.{i+1}: Checking topic -> '{topic}'")
    regulation_results = vectorstore.similarity_search(topic, k=3, filter={"source_type": "regulation"})
    regulation_text = "\n\n".join([doc.page_content for doc in regulation_results])
    search_results = vectorstore.similarity_search(topic, k=6)
    policy_results = [doc for doc in search_results if doc.metadata.get("source_type") != "regulation"]
    policy_text = "\n\n".join([doc.page_content for doc in policy_results])
    prompt = "You are a compliance analyst. Compare the REGULATION text below against the COMPANY POLICY text below, focused on the topic: " + topic + ". Identify specific gaps where the company policy does NOT meet the regulation's requirements. Be precise and concise, quote the specific numbers or rules from each side. If there is no gap, say so clearly. Answer starting with GAP FOUND: Yes or No, then DETAILS: followed by a 2-4 sentence explanation.\n\nREGULATION:\n" + regulation_text + "\n\nCOMPANY POLICY:\n" + policy_text
    response = llm.invoke(prompt)
    if isinstance(response.content, list):
        clean_text = " ".join([part.get("text", "") for part in response.content if isinstance(part, dict)])
    else:
        clean_text = response.content
    all_results.append({"topic": topic, "analysis": clean_text})
    print("Done: " + topic)

print("Step 3: All topics checked. Saving results...")

with open("gap_analysis_results.txt", "w", encoding="utf-8") as f:
    for item in all_results:
        f.write("TOPIC: " + item["topic"] + "\n")
        f.write(item["analysis"] + "\n")
        f.write("\n" + "="*80 + "\n\n")

print("Step 4: Saved to gap_analysis_results.txt")