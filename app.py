from chatbot import analyze_text
from responses import get_response
import streamlit as st
import time

# Configure page
st.set_page_config(
    page_title="MindEase - Mental Health Chatbot",
    page_icon="🧠"
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": get_response("greeting")}
    ]

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Process user input
if prompt := st.chat_input("How are you feeling today?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get bot response (now handles both strings and lists)
    intent = analyze_text(prompt)
    response = get_response(intent)
    
    # Simulate typing (works with both strings and pre-formatted lists)
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        # Handle both strings and pre-formatted messages
        if isinstance(response, str):
            for chunk in response.split(" "):
                full_response += chunk + " "
                time.sleep(0.08)
                message_placeholder.markdown(full_response + "▌")
        else:
            # For pre-formatted messages (like emergency)
            full_response = response
            time.sleep(0.5)
        
        message_placeholder.markdown(full_response)
    
    st.session_state.messages.append({"role": "assistant", "content": full_response})