import streamlit as st
import google.generativeai as genai

# ------------------ Page Config ------------------
st.set_page_config(page_title="Q&A Chatbot")
st.header("Gemini LLM Application")

# ------------------ Sidebar: API Key Input ------------------
st.sidebar.title("Configuration")

api_key = st.sidebar.text_input(
    "Enter your Gemini API Key",
    type="password",
    help="Get your key from https://makersuite.google.com/app/apikey"
)

# Stop app if API key is not entered
if not api_key:
    st.warning("Please enter your Gemini API key in the sidebar to continue.")
    st.stop()

# ------------------ Configure Gemini ------------------
genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

# Initialize chat only once per session
if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat(history=[])

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ------------------ Function ------------------
def get_gemini_response(question):
    response = st.session_state.chat.send_message(question, stream=True)
    return response

# ------------------ User Input ------------------
user_input = st.text_input("Input:", key="input")
submit = st.button("Ask the question")

if submit and user_input:
    response = get_gemini_response(user_input)

    # Save user input
    st.session_state.chat_history.append(("You", user_input))

    st.subheader("The response is")

    full_response = ""
    for chunk in response:
        if chunk.text:
            st.write(chunk.text)
            full_response += chunk.text

    # Save bot response
    st.session_state.chat_history.append(("Bot", full_response))

# ------------------ Chat History ------------------
st.subheader("The chat history is")
for role, text in st.session_state.chat_history:
    st.write(f"**{role}:** {text}")