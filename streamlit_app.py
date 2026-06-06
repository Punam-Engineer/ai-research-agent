import streamlit as st
from agent import run_agent

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🤖"
)

st.title("🤖 AI Research Agent")

question = st.text_input(
    "Ask me anything"
)

if st.button("Submit"):

    if question:

        with st.spinner("Thinking..."):

            answer = run_agent(question)

        st.write("### Answer")
        st.write(answer)