import streamlit as st
from google import genai


st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 My Custom AI Chatbot")

st.markdown("""
    <style>
    .stApp { background-color: Red; color: Green; }
    div[data-testid="stChatInput"] { background-color: #262730 !important; }
    </style>
""", unsafe_allow_html=True)

if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key="YOUR_GEMINI_API_KEY")


if "chat" not in st.session_state:
    st.session_state.chat = st.session_state.client.chats.create(
        model="gemini-3.5-flash-lite",
        config={
            "system_instruction": "Your name is Super Bot. You were built and developed by Gathani Keval. Always be polite and helpful."
        }
    )

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if user_input := st.chat_input("What is on your mind?"):
    
    st.chat_message("user").markdown(user_input)

    st.session_state.messages.append({"role": "user", "content": user_input})

    response = st.session_state.chat.send_message(user_input)
    
   
    with st.chat_message("assistant"):
        st.markdown(response.text)
  
    st.session_state.messages.append({"role": "assistant", "content": response.text})