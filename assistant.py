
import streamlit as st
import base64
from bot import get_bot
llm =get_bot()
# Background image
def get_base64(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

# Function to convert image to base64
def get_base64_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode
    
def set_background(png_file):
    bin_str = get_base64(png_file)
    page_bg_img = f'''
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{bin_str}");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    </style>
    '''
    st.markdown(page_bg_img, unsafe_allow_html=True)

# Ensure the file path is correct
set_background('chat_background.jpg')
''' 
image_path = "image.png"
image_base64 = get_base64_image(image_path)''' 
#image_html = f'''
#<div style="pofsition: fixed; bottom: 10px; left: 10px;">
#    <img src="data:image/png;base64,{image_base64}" alt="Image" style="width:100px;height:100px;">
#</div>
#'''
#st.markdown(image_html, unsafe_allow_html=True)

# Function to display the chatbot interface
def chatbot():
    # Dropdown menu in the sidebar
    model = st.sidebar.selectbox(
        "Choose a model:",
        ["OpenAI 3.5 Turbo", "OpenAI 4.0", "OpenAI Mini", "LLaMA 3", "Mistral"]
    )
    
    st.markdown(
        """
        <h2 style="background: -webkit-linear-gradient(left, red, orange, yellow, green, blue, indigo, violet); -webkit-background-clip: text; color: transparent;">
            TCS Financial ChatBot By Team Lakshya
        </h2>
        """,
        unsafe_allow_html=True
    )
    
    # Initialize session state for storing conversation history
    if "conversation" not in st.session_state:
        st.session_state.conversation = []
    
    # User input
    user_input = st.text_input("You: ", "")
    
    if user_input:
        # Add user message and bot response to conversation history
        st.session_state.conversation.insert(0, ("User", user_input))
        response = llm.invoke({"input":user_input})["answer"]
        #st.session_state.conversation.insert(0, ("Bot", response))
        st.markdown(f"Bot : {response}")

    
    # Display conversation history
    for sender, message in st.session_state.conversation:
        col1, col2 = st.columns([1, 9])
        if sender == "User":
            with col1:
                st.image("https://upload.wikimedia.org/wikipedia/commons/9/99/Sample_User_Icon.png", width=30)
            with col2:
                st.write(f"{sender}: {message}")
        else:
            with col1:
                st.image("https://th.bing.com/th/id/OIP.olRfl_mbmNrdZ2Gw6gdAMwHaHa?rs=1&pid=ImgDetMain", width=30)
                # 
            with col2:
                st.write(f"{sender}: {message}")

# Run the chatbot function
if __name__ == "__main__":
    chatbot()
