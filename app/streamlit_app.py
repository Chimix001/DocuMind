import uuid
from datetime import datetime

import requests
import streamlit as st


# ---------------------------------
# CONFIGURATION
# ---------------------------------

API_URL = "http://127.0.0.1:8000/api"

st.set_page_config(
    page_title="DocuMind | AI Document Chat",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------------------------
# CUSTOM CSS
# ---------------------------------

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(180deg, #F7F8FC 0%, #F0F3FA 100%);
    }

    /* ---------- Sidebar ---------- */
    [data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E9ECF2;
    }

    [data-testid="stSidebar"] .stButton > button {
        background-color: #F4F6FB;
        color: #172033;
        border: 1px solid #E8EBF2;
        transition: all 0.2s ease;
    }

    [data-testid="stSidebar"] .stButton > button:hover {
        background-color: #4F70E8;
        color: white;
        border-color: #4F70E8;
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(79, 112, 232, 0.25);
    }

    /* ---------- Brand ---------- */
    .brand {
        font-size: 28px;
        font-weight: 800;
        color: #172033;
        letter-spacing: -1.2px;
        padding: 6px 0 0 0;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .brand span {
        background: linear-gradient(135deg, #4F70E8, #7C3AED);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .brand-logo {
        font-size: 24px;
    }

    .subtitle {
        color: #8992A5;
        font-size: 12.5px;
        margin-bottom: 22px;
        line-height: 1.5;
    }

    /* ---------- Hero ---------- */
    .hero {
        background: linear-gradient(120deg, #172554 0%, #334EAA 55%, #4F70E8 100%);
        padding: 34px 36px;
        border-radius: 20px;
        color: white;
        margin-bottom: 26px;
        position: relative;
        overflow: hidden;
        box-shadow: 0 12px 32px rgba(23, 37, 84, 0.18);
    }

    .hero::after {
        content: "";
        position: absolute;
        top: -60px;
        right: -60px;
        width: 240px;
        height: 240px;
        background: radial-gradient(circle, rgba(255,255,255,0.13) 0%, transparent 70%);
        border-radius: 50%;
    }

    .hero::before {
        content: "";
        position: absolute;
        bottom: -80px;
        right: 80px;
        width: 180px;
        height: 180px;
        background: radial-gradient(circle, rgba(124, 58, 237, 0.28) 0%, transparent 70%);
        border-radius: 50%;
    }

    .hero h1 {
        font-size: 30px;
        font-weight: 700;
        margin: 0 0 10px 0;
        color: white;
        position: relative;
        z-index: 1;
    }

    .hero p {
        color: #DCE5FF;
        font-size: 14.5px;
        margin: 0;
        position: relative;
        z-index: 1;
        line-height: 1.6;
        max-width: 620px;
    }

    /* ---------- Section labels ---------- */
    .section-label {
        color: #8B93A5;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.3px;
        text-transform: uppercase;
        margin-top: 22px;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .section-label::after {
        content: "";
        flex: 1;
        height: 1px;
        background: linear-gradient(90deg, #E9ECF2, transparent);
    }

    /* ---------- Document cards ---------- */
    .document-card {
        background: #FFFFFF;
        border: 1px solid #E8EBF2;
        border-radius: 12px;
        padding: 12px 14px;
        margin-bottom: 10px;
        transition: all 0.2s ease;
    }

    .document-card:hover {
        border-color: #4F70E8;
        box-shadow: 0 4px 16px rgba(79, 112, 232, 0.12);
    }

    /* ---------- Metric cards ---------- */
    [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E8EBF2;
        border-radius: 16px;
        padding: 18px 20px;
        box-shadow: 0 2px 8px rgba(23, 32, 51, 0.04);
        transition: all 0.2s ease;
    }

    [data-testid="stMetric"]:hover {
        box-shadow: 0 6px 20px rgba(79, 112, 232, 0.12);
        transform: translateY(-2px);
    }

    [data-testid="stMetricLabel"] {
        color: #8992A5 !important;
        font-weight: 600 !important;
        font-size: 12.5px !important;
    }

    [data-testid="stMetricValue"] {
        color: #172033 !important;
        font-weight: 800 !important;
        font-size: 30px !important;
    }

    /* ---------- Buttons ---------- */
    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.2s ease;
        border: 1px solid transparent;
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #4F70E8, #3B5BD9);
        box-shadow: 0 4px 12px rgba(79, 112, 232, 0.3);
    }

    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #3B5BD9, #2E4BC5);
        box-shadow: 0 6px 18px rgba(79, 112, 232, 0.4);
        transform: translateY(-1px);
    }

    /* ---------- Chat messages ---------- */
    .stChatMessage {
        border: 1px solid #EAEDF3;
        border-radius: 16px;
        padding: 14px 16px;
        background-color: white;
        box-shadow: 0 2px 8px rgba(23, 32, 51, 0.03);
        animation: fadeIn 0.3s ease;
    }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(6px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    [data-testid="stChatInput"] {
        border-radius: 14px;
        box-shadow: 0 4px 16px rgba(23, 32, 51, 0.06);
    }

    [data-testid="stChatInput"] textarea {
        border-radius: 14px;
        font-size: 14.5px;
    }

    /* ---------- Empty state ---------- */
    .empty-state {
        background: linear-gradient(135deg, #FFFFFF, #F8FAFF);
        border: 1px dashed #D4DCEF;
        border-radius: 20px;
        padding: 48px 30px;
        text-align: center;
        margin: 24px 0;
    }

    .empty-state-icon {
        font-size: 44px;
        margin-bottom: 10px;
        display: inline-block;
        animation: float 3s ease-in-out infinite;
    }

    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50%      { transform: translateY(-6px); }
    }

    .empty-state h3 {
        color: #172033;
        margin: 8px 0;
        font-size: 20px;
    }

    .empty-state p {
        color: #8992A5;
        font-size: 14px;
        margin: 0;
    }

    .example-chips {
        display: flex;
        gap: 10px;
        justify-content: center;
        flex-wrap: wrap;
        margin-top: 20px;
    }

    .example-chip {
        background: #F4F6FB;
        border: 1px solid #E8EBF2;
        border-radius: 20px;
        padding: 8px 16px;
        font-size: 12.5px;
        color: #4F70E8;
        font-weight: 500;
    }

    /* ---------- Alerts ---------- */
    [data-testid="stAlert"] {
        border-radius: 12px;
    }

    /* ---------- Expander ---------- */
    [data-testid="stExpander"] {
        border: 1px solid #E8EBF2;
        border-radius: 12px;
        background: #FAFBFF;
    }

    /* ---------- File uploader ---------- */
    [data-testid="stFileUploaderDropzone"] {
        border-radius: 12px;
        border: 1.5px dashed #C7D0E3;
        background: #FAFBFF;
        transition: all 0.2s ease;
    }

    [data-testid="stFileUploaderDropzone"]:hover {
        border-color: #4F70E8;
        background: #F4F6FF;
    }

    /* ---------- Footer ---------- */
    footer { visibility: hidden; }

    /* ---------- Scrollbar ---------- */
    ::-webkit-scrollbar { width: 8px; height: 8px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb {
        background: #D4DCEF;
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover { background: #B8C4E0; }
</style>
""", unsafe_allow_html=True)


# ---------------------------------
# SESSION STATE
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "documents" not in st.session_state:
    st.session_state.documents = []

if "last_error" not in st.session_state:
    st.session_state.last_error = None

if "uploader_key" not in st.session_state:
    st.session_state.uploader_key = 0

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4())


# ---------------------------------
# API FUNCTIONS
# ---------------------------------

def get_documents():
    try:
        response = requests.get(f"{API_URL}/documents", timeout=30)
        response.raise_for_status()
        return response.json().get("documents", [])
    except requests.RequestException as exc:
        st.session_state.last_error = str(exc)
        return None


def upload_document(uploaded_file):
    try:
        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type
            )
        }
        response = requests.post(f"{API_URL}/upload", files=files, timeout=300)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as exc:
        st.error(f"Upload failed: {exc}")
        if getattr(exc, "response", None) is not None:
            st.error(exc.response.text)
        return None


def send_message(question: str):
    payload = {
        "question": question,
        "conversation_id": st.session_state.conversation_id
    }

    try:
        response = requests.post(
            f"{API_URL}/chat",
            json=payload,
            timeout=120
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as exc:
        st.error(f"Chat request failed: {exc}")
        if getattr(exc, "response", None) is not None:
            st.error(exc.response.text)
        return None


def delete_document(document_id):
    try:
        response = requests.delete(f"{API_URL}/documents/{document_id}", timeout=30)
        response.raise_for_status()
        return True
    except requests.RequestException as exc:
        st.error(f"Could not delete document: {exc}")
        if getattr(exc, "response", None) is not None:
            st.error(exc.response.text)
        return False


def format_size(size_bytes):
    """Format bytes into a human-readable string."""
    if not size_bytes:
        return ""
    for unit in ["B", "KB", "MB", "GB"]:
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} TB"


# ---------------------------------
# SIDEBAR
# ---------------------------------

with st.sidebar:

    st.markdown(
        '<div class="brand"><span class="brand-logo">📚</span> Docu<span>Mind.</span></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your intelligent document workspace</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="section-label">Upload</div>', unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose a document",
        type=["pdf", "docx", "txt"],
        help="Supported formats: PDF, DOCX and TXT",
        key=f"uploader_{st.session_state.uploader_key}",
        label_visibility="collapsed"
    )

    if uploaded_file is not None:
        size_str = format_size(uploaded_file.size)
        st.caption(f"📎 {uploaded_file.name} · {size_str}")

        if st.button(
            "Upload and process",
            use_container_width=True,
            type="primary",
            key="upload_btn"
        ):
            with st.spinner("Processing your document..."):
                result = upload_document(uploaded_file)

            if result:
                st.success("Document indexed successfully!")
                st.session_state.messages = []
                st.session_state.conversation_id = str(uuid.uuid4())
                st.session_state.documents = get_documents() or []
                st.session_state.uploader_key += 1
                st.rerun()

    st.markdown('<div class="section-label">Library</div>', unsafe_allow_html=True)

    if st.button("↻ Refresh documents", use_container_width=True, key="refresh_btn"):
        documents = get_documents()
        if documents is not None:
            st.session_state.documents = documents
            st.rerun()

    # Initial document fetch
    if not st.session_state.documents:
        documents = get_documents()
        if documents is not None:
            st.session_state.documents = documents

    documents = st.session_state.documents

    if documents:
        st.caption(f"{len(documents)} document(s) in your library")

        for document in documents:
            document_id = document.get("document_id")
            filename = document.get("filename", "Untitled document")
            chunks = document.get("chunks", 0)

            with st.container(border=True):
                col_a, col_b = st.columns([4, 1])
                with col_a:
                    st.markdown(f"📄 **{filename}**")
                    st.caption(f"{chunks} indexed chunks")
                with col_b:
                    if st.button(
                        "🗑",
                        key=f"delete_{document_id}",
                        help="Delete document",
                        use_container_width=True
                    ):
                        if delete_document(document_id):
                            st.session_state.documents = get_documents() or []
                            st.rerun()
    else:
        st.info("No documents uploaded yet.")

    st.markdown("---")
    st.caption("DocuMind · AI Document Assistant")


# ---------------------------------
# MAIN CHAT AREA
# ---------------------------------

st.markdown("""
<div class="hero">
    <h1>Chat with your documents.</h1>
    <p>
        Upload your files, ask questions, and get answers grounded
        in your documents — instantly, accurately, and privately.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------------------------
# DOCUMENT STATUS METRICS
# ---------------------------------

documents = st.session_state.documents

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📄 Documents uploaded", len(documents))

with col2:
    total_chunks = sum(doc.get("chunks", 0) for doc in documents)
    st.metric("🧩 Indexed chunks", total_chunks)

with col3:
    st.metric("💬 Messages", len(st.session_state.messages))


st.markdown("---")

st.markdown('<div class="section-label">Conversation</div>', unsafe_allow_html=True)

if not st.session_state.messages:
    st.markdown("""
    <div class="empty-state">
        <div class="empty-state-icon">💬</div>
        <h3>What would you like to know?</h3>
        <p>Start a conversation with your uploaded documents.</p>
        <div class="example-chips">
            <span class="example-chip">Summarize this document</span>
            <span class="example-chip">What are the key findings?</span>
            <span class="example-chip">List the main action items</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


# Display previous conversation messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander(f"📎 View sources ({len(message['sources'])})"):
                for i, source in enumerate(message["sources"], 1):
                    st.markdown(f"**Source {i}**")
                    st.write(source)
                    if i < len(message["sources"]):
                        st.divider()


# ---------------------------------
# CHAT INPUT
# ---------------------------------

question = st.chat_input("Ask anything about your documents...")

if question:
    if not documents:
        st.warning("Please upload a document before chatting.")
    else:
        # Display user message
        st.session_state.messages.append({
            "role": "user",
            "content": question,
            "timestamp": datetime.now().isoformat()
        })

        with st.chat_message("user"):
            st.markdown(question)

        # Generate AI response
        with st.chat_message("assistant"):
            with st.spinner("Searching your documents..."):
                result = send_message(question)

            if result:
                answer = result.get("answer", "I couldn't generate an answer.")
                sources = result.get("sources", [])

                st.markdown(answer)

                if sources:
                    with st.expander(f"📎 View sources ({len(sources)})"):
                        for i, source in enumerate(sources, 1):
                            st.markdown(f"**Source {i}**")
                            st.write(source)
                            if i < len(sources):
                                st.divider()

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources,
                    "timestamp": datetime.now().isoformat()
                })
            else:
                st.warning(
                    "I couldn't process your question. Please try again."
                )