import streamlit as st

from support.persona import detect_persona
from rag.retriever import retrieve
from support.response_generator import generate_response
from support.escalation import check_escalation
from support.handoff import create_summary

st.title("Persona Support Agent")

query = st.text_area("Enter your issue")

if st.button("Submit"):

    persona = detect_persona(query)

    docs = retrieve(query)

    retrieved_text = "\n".join(
        [doc.page_content for doc in docs]
    )

    response = generate_response(
        persona,
        retrieved_text
    )

    st.subheader("Detected Persona")
    st.write(persona)

    st.subheader("Retrieved Sources")

    for doc in docs:
        st.write(doc.metadata["source"])

    st.subheader("Response")
    st.write(response)

    escalate = check_escalation(query, docs)

    if escalate:

        st.error(
            "Escalated to Human Support"
        )

        summary = create_summary(
            persona,
            query,
            docs
        )

        st.json(summary)