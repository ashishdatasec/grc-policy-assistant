from pdf_report import generate_pdf
from gap_detection import detect_gaps, TOPICS
import streamlit as st
import shutil, os, tempfile
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

st.set_page_config(page_title="GRC Policy Assistant", page_icon="✅", layout="centered")

st.title("GRC Policy Assistant")
st.write("Upload your company policy and check it against regulatory requirements.")
st.divider()

def ingest_pdf(uploaded_file, source_type, vectorstore):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.getvalue())
        tmp_path = tmp.name

    reader = PdfReader(tmp_path)
    full_text = "\n".join([page.extract_text() or "" for page in reader.pages])
    os.remove(tmp_path)

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = splitter.split_text(full_text)

    docs = [
        Document(page_content=chunk, metadata={"source_type": source_type, "filename": uploaded_file.name})
        for chunk in chunks
    ]
    vectorstore.add_documents(docs)
    return len(docs)

st.header("Step 1: Upload Documents")

col1, col2 = st.columns(2)
with col1:
    policy_file = st.file_uploader("Company Policy (PDF)", type="pdf")
    if policy_file is not None:
        st.success(f"✅ {policy_file.name}")

with col2:
    regulation_file = st.file_uploader("Regulatory Document (PDF)", type="pdf")
    if regulation_file is not None:
        st.success(f"✅ {regulation_file.name}")

st.divider()
st.header("Step 2: Run Analysis")

if not policy_file or not regulation_file:
    st.info("👆 Please upload both documents above to run the analysis.")

if st.button("Check Compliance Gaps", type="primary", disabled=not (policy_file and regulation_file)):
    progress_text = st.empty()
    progress_bar = st.progress(0)

    # Reset DB har run pe — purana data interfere na kare
    if os.path.exists("./chroma_db"):
        shutil.rmtree("./chroma_db")

    embeddings_model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    vectorstore = Chroma(persist_directory="./chroma_db", embedding_function=embeddings_model)

    progress_text.write("Reading and embedding company policy...")
    ingest_pdf(policy_file, "company_policy", vectorstore)

    progress_text.write("Reading and embedding regulatory document...")
    ingest_pdf(regulation_file, "regulation", vectorstore)

    all_results = {}
    total = len(TOPICS)
    for i, topic in enumerate(TOPICS):
        progress_text.write(f"Analyzing: **{topic.title()}** ({i+1}/{total})")
        all_results[topic] = detect_gaps(topic)
        progress_bar.progress((i + 1) / total)

    progress_text.empty()
    progress_bar.empty()
    st.success("✅ Analysis complete!")

    for topic, result in all_results.items():
        with st.expander(f"📋 {topic.title()}"):
            st.write(result)

    st.divider()
    pdf_bytes = generate_pdf(all_results)
    st.download_button(
        label="📄 Download PDF Report",
        data=pdf_bytes,
        file_name="Compliance_Gap_Report.pdf",
        mime="application/pdf",
        type="primary"
    )