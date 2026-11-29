import streamlit as st
from chatbot import get_answer

# Page configuration
st.set_page_config(
    page_title="University FAQ Chatbot",
    page_icon="🎓",
    layout="centered"
)

# Title
st.title("🎓 University FAQ Chatbot")
st.caption("Ask me anything about university admissions, fees, exams and more.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# User input
user_question = st.chat_input("Ask your question here...")

if user_question:

    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": user_question}
    )

    with st.chat_message("user"):
        st.markdown(user_question)

    # Generate chatbot response
    answer = get_answer(user_question)

    # Display chatbot response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.markdown(answer)