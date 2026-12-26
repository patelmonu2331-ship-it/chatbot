
import streamlit as st

st.title("💬 My Chat Application")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
user_input = st.chat_input("Type your message here...")

if user_input:
    # Display user message
    st.chat_message("user").write(user_input)

    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    # Simple chatbot response
    response = "Hello! You said: " + user_input

    # Display bot response
    with st.chat_message("assistant"):
        st.write(response)

    # Save bot response
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
