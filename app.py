
# Imports
import streamlit as st
from ai import get_ai_response, ai_generate_quiz

# Setting Page Configuration
st.set_page_config(
          page_title="THE GUIDER",
          page_icon="🧭"
)

with open("style.css") as f:
          st.markdown(
                    f"<style>{f.read()}</style>",
                    unsafe_allow_html=True
          )

# Sidebar
st.sidebar.title("THE GUIDER")
st.sidebar.write(
          "Your AI-powered coding and homework assistant."
)


st.sidebar.subheader("Model")
st.sidebar.write("Gemini 3.1 Flash Lite")


st.sidebar.subheader("📚 Subject")
st.session_state.subject = st.sidebar.selectbox(
          "Choose a subject",
          (
                    "General",
                    "Python",
                    "Computer Science",
                    "Mathematics",
                    "Physics"
          )
)


st.sidebar.subheader("🎭 Tutor Mode")
st.session_state.tutor_mode = st.sidebar.selectbox(
          "Choose a mode",
          (
                    "Coding Mentor",
                    "Homework Tutor",
                    "Exam Prep",
                    "Explain Like I'm 12"
          )
)


st.session_state.response_length = st.sidebar.selectbox(
          "Choose response length",
          (
                    "Short",
                    "Medium",
                    "Detailed"
          )
)


st.sidebar.subheader("📝 Quiz Generator")
quiz_difficulty = st.sidebar.selectbox(
          "Difficulty",
          ["Easy", "Medium", "Hard"]
)
quiz_questions = st.sidebar.slider("Number of Questions", 3, 10, 5)
generate_quiz = st.sidebar.button("📝 Quiz Me!")

st.title(" 🤖 THE GUIDER")


# Create chat history
if "messages" not in st.session_state:
          st.session_state.messages = []
          


# Welcome screen (only show if chat is empty)
if len(st.session_state.messages) == 0:
    st.markdown(
        """

        Your AI-powered coding and learning companion.

        I can help you with:

        💻 Programming & debugging  
        📚 Homework help  
        🧮 Mathematics  
        ⚡ Physics  
        🧠 Computer Science  

        Try asking:

        - "Explain recursion like I'm a beginner"
        - "Help me debug my Python code"
        - "Teach me Newton's laws"
        """
    )


# Display previous messages
for message in st.session_state.messages:
          
          if message["role"] == "assistant":
                    avatar = "🧭"
          else:
                    avatar = "🧑‍🎓"
          
          with st.chat_message(message["role"], avatar=avatar):
                    st.markdown(message["content"])


                    
# User types a message
prompt = st.chat_input("Ask me anything...")
if prompt:
          
          # Save the user's message
          st.session_state.messages.append(
                    {"role": "user", "content": prompt}
          )
          
          # Display it immediately 
          with st.chat_message("user", avatar="🧑‍🎓"):
                    st.markdown(prompt)
                    
          # AI reponse
          try:
                    with st.spinner("THE GUIDER is thinking..."):        
                              
                              response = get_ai_response(
                                        st.session_state.messages,
                                        st.session_state.tutor_mode,
                                        st.session_state.subject,
                                        st.session_state.response_length
                              )
          
          except Exception as e:
                    st.error(f"Error: {e}")
                    
                    response = (
                              "Brochacho I couldn't reach Gemini right now.\n\n"
                              "Please try again in a moment."
                    )
          
                    
          # Save AI response
          st.session_state.messages.append(
                    {"role": "assistant", "content": response}
          )
          
          # Display AI response
          with st.chat_message("assistant", avatar="🧭"):
                    st.markdown(response)
                    

# Generate a Quiz
if generate_quiz:
          quiz = ai_generate_quiz(st.session_state.subject, quiz_difficulty, quiz_questions)
          
          with st.chat_message("assistant", avatar="🧭"):
                    st.markdown(quiz)
          
          st.session_state.messages.append(
                    {
                              "role": "assistant",
                              "content": quiz
                    }
          )


st.sidebar.subheader("Conversation")
user_messages = len(
    [
        message for message in st.session_state.messages
        if message["role"] == "user"
    ]
)
st.sidebar.write(
f"Questions Asked: {user_messages}"
)
if st.sidebar.button("🗑️ Clear Chat"):
          st.session_state.messages = []
          st.rerun()
          

def create_chat_export(messages):
          chat_text = "🤖 THE GUIDER - Chat Export\n\n"
          
          for message in messages:
                    if message["role"] == "user":
                              chat_text += "🧑‍🎓 You:\n"
                    else:
                              chat_text += "🧭 THE GUIDER:\n"
                              
                    chat_text += message["content"]
                    chat_text += "\n\n" + "-" * 40 + "\n\n"
                    
          return chat_text


if len(st.session_state.messages) > 0:
          
          chat_export = create_chat_export(
                    st.session_state.messages
          )
          
          st.sidebar.download_button(
                    label="📥 Export Chat",
                    data=chat_export,
                    file_name="the_guider_chat.txt",
                    mime="text/plain"
          )




