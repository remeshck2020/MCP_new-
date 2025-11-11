import streamlit as st
import base64

# Background image
def get_base64(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def set_background(png_file):
    bin_str = get_base64(png_file)
    page_bg_img = f'''
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{bin_str}");
        background-size: contain;
        background-repeat: no-repeat;
        background-attachment: fixed;
        background-position: left bottom;
    }}
    </style>
    '''

    st.markdown(page_bg_img, unsafe_allow_html=True)

# Ensure the file path is correct
set_background('image.png')

# Title page
# st.title("TCS Financial Chat bot")
# Title with multiple colors using HTML and CSS
st.markdown("""
    <h1 style='text-align: center;'>
        <span style='color: red;'>T</span>
        <span style='color: orange;'>C</span>
        <span style='color: yellow;'>S</span>
        <span style='color: green;'> </span>
        <span style='color: blue;'>F</span>
        <span style='color: indigo;'>i</span>
        <span style='color: violet;'>n</span>
        <span style='color: red;'>a</span>
        <span style='color: orange;'>n</span>
        <span style='color: yellow;'>c</span>
        <span style='color: green;'>i</span>
        <span style='color: blue;'>a</span>
        <span style='color: indigo;'>l</span>
        <span style='color: violet;'> </span>
        <span style='color: red;'>C</span>
        <span style='color: orange;'>h</span>
        <span style='color: yellow;'>a</span>
        <span style='color: green;'>t</span>
        <span style='color: blue;'> </span>
        <span style='color: indigo;'>b</span>
        <span style='color: violet;'>o</span>
        <span style='color: red;'>t</span>
    </h1>
""", unsafe_allow_html=True)
# Define the button with an icon
if st.button(" Assistant", key="assistant_button"):
    st.session_state.page = "Assistant"

#Add a line of text at the bottom left
bottom_left_text = '''
<div style="position: fixed; bottom: 10px; left: 10px;">
    <p style="color: white; font-size: 16px;">This is a line of text at the bottom left.</p>
</div>
'''
st.markdown(bottom_left_text, unsafe_allow_html=True)


#st.markdown(button_html, unsafe_allow_html=True)
