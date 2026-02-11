import streamlit as st
from agents.ingest import ingest
from graph import pipeline

st.set_page_config(
    page_title="Retail Insights Assistant",
    layout="wide"
)

st.title("📊 Retail Insights Assistant (GenAI)")

# -------------------------------------------------
# Database initialization (runs once)
# -------------------------------------------------
@st.cache_resource
def initialize_db():
    ingest()
    return True

initialize_db()

# -------------------------------------------------
# Session state for conversation history
# -------------------------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------------------------------
# Sidebar
# -------------------------------------------------
with st.sidebar:
    st.header("⚙️ Controls")
    show_sql = st.checkbox("Show SQL", value=True)
    show_data = st.checkbox("Show Data", value=True)
    show_eval = st.checkbox("Show Evaluation", value=True)

# -------------------------------------------------
# User Input
# -------------------------------------------------
query = st.text_input(
    "Ask a retail business question:",
    placeholder="e.g. Which category had the highest sales?"
)

# -------------------------------------------------
# Run Pipeline
# -------------------------------------------------
if st.button("Run Analysis") and query:

    with st.spinner("Analyzing sales data..."):
        sql, df, validation, insight, summary, evaluation = pipeline(query)

    st.session_state.history.append((query, insight))

    # -------------------------------------------------
    # Layout
    # -------------------------------------------------
    col1, col2 = st.columns(2)

    with col1:
        if show_sql:
            st.subheader("🧠 Generated SQL")
            st.code(sql, language="sql")

        st.subheader("✅ Validation")
        st.success(validation)

        st.subheader("📌 Executive Summary")
        st.write(summary)

    with col2:
        st.subheader("📈 Insights")
        st.write(insight)

        if show_data:
            st.subheader("📊 Query Result")
            st.dataframe(df, use_container_width=True)

    # -------------------------------------------------
    # Evaluation Output
    # -------------------------------------------------
    if show_eval:
        st.divider()
        st.subheader("🧪 Evaluation Report")

        st.json(evaluation)

# -------------------------------------------------
# Conversation History
# -------------------------------------------------
if st.session_state.history:
    st.divider()
    st.subheader("💬 Conversation History")

    for q, i in reversed(st.session_state.history[-5:]):
        st.markdown(f"**Q:** {q}")
        st.markdown(f"**Insight:** {i}")
        st.markdown("---")
