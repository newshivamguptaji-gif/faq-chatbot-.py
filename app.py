
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Python SHIVAM GUPTA Chatbot",
    page_icon="🤖"
)

# Chatbot title
st.title("🤖 Python SHIVAM GUPTA Chatbot")
st.write("Ask me questions about Python, AI and Data Science!")

# Questions and answers
faq = {
    "hello": "Hello! Welcome to sg chatbot.",
    "hi": "Hi! How can I help you?",
    "what is python": "Python is a high-level programming language.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is data science": "Data Science is the study of data to find useful information.",
    "what is machine learning": "Machine Learning allows computers to learn from data.",
    "who created python": "Guido van Rossum created Python.",
    "what is numpy": "NumPy is a Python library for numerical computing.",
    "what is pandas": "Pandas is used for data analysis.",
    "what is chatbot": "A chatbot is a program that communicates with users;this is developed by shivam gupta",
    "bye": "Goodbye! Have a nice day.",
    "sg": "shivam gupta",
    "how are you":" I'm just a sg chatbot, but I'm doing great! How about you?",
}

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Take user input
user_input = st.chat_input("Ask your question...")

if user_input:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Find answer
    question = user_input.lower().strip()

    answer = faq.get(
        question,
        "Sorry, I don't know that answer yet. Try another question!"
    )

    # Display chatbot answer
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()
