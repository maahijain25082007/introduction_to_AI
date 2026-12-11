
import streamlit as st
from rag import answer_question
import base64

st.set_page_config(
    page_title="KumbhMitra",
    page_icon="🪷",
    layout="centered"
)

# ---------- Mandala SVG ----------
petals = "".join(
    f'<ellipse cx="0" cy="-65" rx="18" ry="45" transform="rotate({i * 22.5})"/>'
    for i in range(16)
)

mandala_svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300" viewBox="0 0 300 300">
<g fill="none" stroke="#B96D45" stroke-width="1.5" transform="translate(150 150)">
    <circle r="35"/><circle r="60"/><circle r="85"/><circle r="110"/><circle r="135"/>
    {petals}
    <circle r="15"/>
</g>
</svg>
"""

mandala_b64 = base64.b64encode(mandala_svg.encode("utf-8")).decode("utf-8")

# ---------- CSS ----------
css = """
<style>

/* ===== Base ===== */
.stApp {
    background-color: #FAF6EF !important;
    color: #49352A !important;
    isolation: isolate;
}

/* ===== Mandala layer (behind all content) ===== */
/* ===== Mandala layer (behind all content) ===== */
.stApp::before {
    content: "";
    position: fixed;
    top: 0;
    bottom: 0;
    right: 0;
    left: 0;
    z-index: -1;
    pointer-events: none;
    opacity: 0.3;
    background-image:
        url("data:image/svg+xml;base64,MANDALA_B64"),
        url("data:image/svg+xml;base64,MANDALA_B64"),
        url("data:image/svg+xml;base64,MANDALA_B64"),
        url("data:image/svg+xml;base64,MANDALA_B64");
    background-repeat: no-repeat;
    background-size: 340px 340px;
    background-position:
        left -110px top -110px,
        right -110px top -110px,
        left -110px bottom -110px,
        right -110px bottom -110px;
}

/* When the sidebar is open, start the layer after it so the left mandalas are visible */
.stApp:has(section[data-testid="stSidebar"][aria-expanded="true"])::before {
    left: 21rem;
}

/* ===== Make containers transparent so the mandala shows ===== */
header[data-testid="stHeader"],
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: transparent !important;
}

.block-container {
    max-width: 850px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* ===== Sidebar ===== */
section[data-testid="stSidebar"] {
    background-color: #F0E5D5 !important;
}
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #49352A !important;
}

/* ===== Text ===== */
h1, h2, h3 { color: #75452D !important; }
[data-testid="stMarkdownContainer"] p { color: #49352A !important; }

/* ===== Chat messages ===== */
[data-testid="stChatMessage"] {
    background-color: rgba(255, 253, 249, 0.85) !important;
    border: 1px solid #E9DCCB !important;
    border-radius: 16px;
    padding: 1rem;
    margin-bottom: 1rem;
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3 {
    color: #49352A !important;
}

/* ===== "View Retrieved Records" as a plain link ===== */
[data-testid="stExpander"],
[data-testid="stExpander"] details {
    border: none !important;
    background: transparent !important;
}
[data-testid="stExpander"] summary {
    padding-left: 0 !important;
    color: #75452D !important;
    text-decoration: underline;
}
[data-testid="stExpander"] summary svg {
    display: none !important;
}
[data-testid="stExpander"] summary p {
    color: #75452D !important;
    font-size: 0.9rem;
}

/* ===== Bottom input area ===== */
[data-testid="stBottom"] {
    background: linear-gradient(
        to bottom,
        rgba(250, 246, 239, 0) 0%,
        rgba(232, 212, 208, 0.9) 45%
    ) !important;
}
[data-testid="stBottom"] > div {
    background: transparent !important;
}
[data-testid="stBottom"]::before {
    background: transparent !important;
}

[data-testid="stChatInput"] {
    background-color: rgba(226, 196, 190, 0.6) !important;
    border: 1px solid #DCC6AE !important;
    border-radius: 16px !important;
}
[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: #49352A !important;
}

/* ===== Buttons ===== */
.stButton > button {
    background-color: #B96D45 !important;
    color: #FFFFFF !important;
    border: none;
    border-radius: 12px;
    padding: 0.6rem 1.2rem;
}
.stButton > button:hover {
    background-color: #965335 !important;
}

hr { border-color: #E5D5C2 !important; }

/* ===== Lotus divider ===== */
.lotus-divider {
    display: flex;
    align-items: center;
    gap: 14px;
    margin: 1rem 0 1.5rem 0;
}
.lotus-divider .line {
    flex: 1;
    height: 1px;
    background: #E5D5C2;
}

</style>
""".replace("MANDALA_B64", mandala_b64)

st.markdown(css, unsafe_allow_html=True)


# ---------- Sidebar ----------
with st.sidebar:

    st.markdown("# 🪷 KumbhMitra")
    st.markdown("### Your Kumbh Mela guide")

    st.write(
        "Ask questions about the history, "
        "traditions, rituals and significance "
        "of Kumbh Mela."
    )

    st.divider()

    st.markdown("### About")

    st.write(
        "KumbhMitra is an AI chatbot built using "
        "Retrieval-Augmented Generation (RAG), "
        "Streamlit and Ollama."
    )
    st.sidebar.markdown("""
<div style="
    font-size: 13px;
    color: #806B5B;
    background-color: #E8DCCB;
    padding: 12px;
    border-radius: 10px;
    margin-top: 15px;
">
    <b>⚠️ Disclaimer</b><br><br>
    KumbhMitra is an AI-powered chatbot and may
    sometimes provide inaccurate or incomplete
    information. Please verify important details,
    through official sources.
</div>
""", unsafe_allow_html=True)

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ---------- Header ----------
st.markdown(
    "<h1 style='text-align:center;'>🪷 KumbhMitra</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; color:#96745C;'>"
    "Your spiritual guide to Kumbh Mela"
    "</p>",
    unsafe_allow_html=True
)

# Divider with small lotus in the middle
st.markdown(
    """
    <div class="lotus-divider">
        <div class="line"></div>
        <svg width="34" height="22" viewBox="0 0 34 22">
            <g fill="none" stroke="#C9A58C" stroke-width="1">
                <path d="M17 20 C12 14 12 7 17 2 C22 7 22 14 17 20Z"/>
                <path d="M17 20 C10 18 6 12 6 7 C12 8 16 13 17 20Z"/>
                <path d="M17 20 C24 18 28 12 28 7 C22 8 18 13 17 20Z"/>
                <path d="M17 20 C8 21 3 18 1 14 C7 12 13 15 17 20Z"/>
                <path d="M17 20 C26 21 31 18 33 14 C27 12 21 15 17 20Z"/>
            </g>
        </svg>
        <div class="line"></div>
    </div>
    """,
    unsafe_allow_html=True
)


# ---------- Chat history ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

q = st.chat_input("Ask anything about Kumbh Mela...")

if q:
    st.session_state.messages.append({"role": "user", "content": q})

    with st.spinner("KumbhMitra is thinking..."):
        try:
            answer, context = answer_question(q)
        except Exception as e:
            answer = f"Something went wrong: {e}"
            context = ""

    st.session_state.messages.append(
        {"role": "assistant", "content": answer, "context": context}
    )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("context"):
            with st.expander("View Retrieved Records"):
                st.write(message["context"])


# ---------- Welcome message ----------
if not st.session_state.messages:
    st.markdown(
        """
        <div style="
            text-align:center;
            background-color:rgba(255,253,249,0.85);
            border:1px solid #E9DCCB;
            border-radius:20px;
            padding:30px;
            margin-top:20px;
        ">
            <h3>Namaste! 🙏</h3>
            <p style="color:#96745C;">
                Welcome to KumbhMitra.<br>
                How can I help you explore Kumbh Mela today?
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )