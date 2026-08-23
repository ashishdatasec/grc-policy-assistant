from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_chroma import Chroma

load_dotenv()

def detect_gaps(topic):
    embeddings_model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    vectorstore = Chroma(
        persist_directory="./chroma_db",
        embedding_function=embeddings_model
    )
    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash")

    regulation_results = vectorstore.similarity_search(
        topic, k=3, filter={"source_type": "regulation"}
    )
    regulation_text = "\n\n".join([doc.page_content for doc in regulation_results])

    policy_results = vectorstore.similarity_search(
        topic, k=3, filter={"source_type": {"$ne": "regulation"}}
    )
    policy_text = "\n\n".join([doc.page_content for doc in policy_results])

    prompt = f"""You are a compliance analyst. Compare the REGULATION text below against the COMPANY POLICY, focused on the topic: "{topic}"

Identify specific gaps where the company policy does NOT meet the regulation's requirements.
Be precise - quote the specific numbers or rules from each side.
If there is no gap, say so clearly.
Do not use markdown bold (**) or italic (*) formatting anywhere in your response. Write in plain text only.

REGULATION:
{regulation_text}

POLICY:
{policy_text}
"""
    response = llm.invoke(prompt)
    content = response.content
    if isinstance(content, list):
        text_parts = [block.get("text", "") for block in content if isinstance(block, dict) and block.get("type") == "text"]
        return "\n".join(text_parts)
    return content


TOPICS = [
    "password and authentication requirements",
    "data retention policy",
    "data breach notification timeline",
    "access control and least privilege",
    "data subject consent requirements"
]

def detect_all_gaps():
    results = {}
    for topic in TOPICS:
        results[topic] = detect_gaps(topic)
    return results