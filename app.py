import streamlit as st
import google.generativeai as genai
import os

# --- Page Configuration ---
st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖")
st.title("🤖 Simple Gemini Chatbot")

# --- API Configuration ---
# It's best practice to use environment variables for API keys, especially on AWS.
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("⚠️ GEMINI_API_KEY environment variable not found. Please set it to continue.")
    st.stop()

genai.configure(api_key=api_key)

# Initialize the model (using 1.5-flash as it is fast and cost-effective for chat)
model = genai.GenerativeModel('gemini-1.5-flash')

# --- Session State Management ---
# We store the chat session in Streamlit's session_state to maintain history across reruns
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])

# --- Display Chat History ---
for message in st.session_state.chat_session.history:
    # Gemini uses 'model' for itself and 'user' for the human
    role = "assistant" if message.role == "model" else "user"
    with st.chat_message(role):
        st.markdown(message.parts[0].text)

# --- User Input ---
if prompt := st.chat_input("Ask me anything..."):
    # Display user's prompt in the UI
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Send message to Gemini and get the response
    with st.chat_message("assistant"):
        try:
            # send_message automatically appends the turn to the chat history
            response = st.session_state.chat_session.send_message(prompt)
            st.markdown(response.text)
        except Exception as e:
            st.error(f"An error occurred: {e}")