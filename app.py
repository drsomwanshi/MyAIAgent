import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Import your existing tools
from tools import get_current_datetime, save_note

# 1. Load environment variables
load_dotenv()

st.set_page_config(page_title="My AI Agent", page_icon="🤖")
st.title("🤖 Dr. D. R. Somwanshi, Personal AI Agent")
st.caption("Ask me for the current time or tell me to save a note!")

if not os.getenv("GEMINI_API_KEY"):
    st.error("GEMINI_API_KEY not found. Please check your .env file.")
    st.stop()

# fr changes


# 2. Initialize BOTH the client and chat session once per browser session
if "chat" not in st.session_state:
    st.session_state.client = genai.Client()
    agent_config = types.GenerateContentConfig(
        system_instruction=(
            "You are a helpful personal assistant agent. "
            "Use your available tools whenever the user asks for the time or "
            "wants to save a note. Always confirm once a tool action is complete."
        ),
        tools=[get_current_datetime, save_note],
        temperature=0.2,
    )
    st.session_state.chat = st.session_state.client.chats.create(
        model="gemini-3.5-flash-lite",
        config=agent_config
    )



# old
# 2. Initialize the Gemini client and chat session once per browser session
# if "chat" not in st.session_state:
#     client = genai.Client()
#     agent_config = types.GenerateContentConfig(
#         system_instruction=(
#             "You are a helpful personal assistant agent. "
#             "Use your available tools whenever the user asks for the time or "
#             "wants to save a note. Always confirm once a tool action is complete."
#         ),
#         tools=[get_current_datetime, save_note],
#         temperature=0.2,
#     )
#     st.session_state.chat = client.chats.create(
#         model="gemini-3.5-flash-lite",
#         config=agent_config
#     )

# 3. Initialize message history for the UI
if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Display previous chat messages on screen
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 5. Handle new user input from the browser chat box
if prompt := st.chat_input("Type your message here..."):
    # Show user message in UI
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get agent response and show in UI
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = st.session_state.chat.send_message(prompt)
                st.markdown(response.text)
                st.session_state.messages.append(
                    {"role": "assistant", "content": response.text}
                )
            except Exception as e:
                st.error(f"Error: {e}")
