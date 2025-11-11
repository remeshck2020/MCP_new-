import streamlit as st

# Define the pages
PAGES = {
    "Home": "home.py",
    "Assistant": "assistant.py"
}

# Get the session state
if "page" not in st.session_state:
    st.session_state.page = "Home"

# Load the selected page
page = PAGES.get(st.session_state.page, "home.py")
exec(open(page).read())
