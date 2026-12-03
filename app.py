import streamlit as st
from agent_system.agents.supervisor import AgentSupervisor

st.set_page_config(
    page_title="Uaminifu AI",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ Uaminifu AI")
st.caption("Agentic Legal Integrity System for the Advocates Complaints Commission (ACC)")

@st.cache_resource
def get_supervisor():
    return AgentSupervisor()

supervisor = get_supervisor()

# Sidebar
st.sidebar.header("Knowledge Library")
uploaded_files = st.sidebar.file_uploader(
    "Upload PDF documents",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    for f in uploaded_files:
        result = supervisor.ingest_pdf(f.getvalue(), f.name)
        if result["status"] == "success":
            st.sidebar.success(f"Indexed: {f.name}")
        else:
            st.sidebar.info(f"Already indexed: {f.name}")

docs = supervisor.memory.list_documents()
st.sidebar.write("**Loaded documents:**")
for doc in docs:
    st.sidebar.write(f"📄 {doc['filename']}")

# Main area
st.subheader("Choose Agent Workflow")

mode = st.selectbox(
    "Workflow",
    ["research", "legal", "report", "audit", "full"],
    format_func=lambda x: {
        "research": "🔍 Research – Extract facts & evidence",
        "legal": "📜 Legal – Analyse against Advocates Act / ACC rules",
        "report": "📋 Report – Generate structured case report",
        "audit": "✅ Audit – Verify findings against evidence",
        "full": "🔄 Full Pipeline (Research → Legal → Report → Audit)"
    }[x]
)

query = st.text_area(
    "What should the agents do?",
    height=120,
    placeholder="Example: Summarise the key allegations and identify any contradictions between the parties."
)

if st.button("Run Agents", type="primary"):
    if not query.strip():
        st.warning("Please enter a question or instruction.")
    elif not docs:
        st.warning("Please upload at least one PDF first.")
    else:
        with st.spinner("Uaminifu agents are working..."):
            result = supervisor.run_workflow(query=query, mode=mode)

        st.subheader("Results")

        if mode != "full":
            st.markdown(result["answer"])
        else:
            st.header("🔍 Research Findings")
            st.markdown(result["research"]["answer"])

            st.header("📜 Legal Analysis")
            st.markdown(result["legal"]["answer"])

            st.header("📋 Case Report")
            st.markdown(result["report"]["answer"])

            st.header("✅ Independent Audit")
            st.markdown(result["audit"]["answer"])
