import streamlit as st
import time

# Set up the page with a romantic title
st.set_page_config(page_title="For My Stella ❤️", page_icon="💖")

# Custom CSS for a soft pink background and styled text
st.markdown("""
    <style>
    .stApp {
        background-color: #fff0f3;
    }
    h1 {
        color: #c9184a;
        text-align: center;
        font-family: 'Dancing Script', cursive;
    }
    .love-text {
        font-size: 24px;
        color: #ff4d6d;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# Main Page Content
st.title("Hey Stella... 🌹")

st.markdown("<p class='love-text'>I wrote a little code just to tell you something special.</p>", unsafe_allow_html=True)

# Heart Animation Logic
if st.button('Click for a Surprise'):
    st.balloons() # Animated balloons fly up the screen
    
    # Simple animation loop
    placeholder = st.empty()
    for i in range(3):
        for emoji in ["❤️", "💖", "💗", "💓", "💘"]:
            placeholder.markdown(f"<h1 style='font-size: 100px;'>{emoji}</h1>", unsafe_allow_html=True)
            time.sleep(0.4)
    
    st.success("You are the most amazing person in my world!")
    st.snow() # Creates a "falling hearts" effect (looks like snow, but romantic in context)

# Add a sweet image or GIF
st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNHJueGZueGZueGZueGZueGZueGZueGZueGZueGZueGZueGZueGZueCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/l4pTdcifPKUYMl3uU/giphy.gif")