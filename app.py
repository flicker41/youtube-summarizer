import streamlit as st
from rag_core import build_rag_chain, ask_question

st.title("YouTube RagBot")

url = st.text_input("YouTube URL or Video ID")
question = st.text_input("Ask a question about the video")

if st.button("Get Answer"):
    if url and question:
        with st.spinner("Processing..."):
            try:
                chain = build_rag_chain(url.strip())
                answer = ask_question(chain, question.strip())
                st.write(answer)
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter both a URL/ID and a question.")