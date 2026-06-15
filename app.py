import streamlit as st
from src.generator import generate_post

st.set_page_config(page_title="LinkedIn Post Generator")

st.title("💼 AI LinkedIn Post Generator")

topic = st.text_input("Enter Topic")

tone = st.selectbox(
    "Select Tone",
    ["Professional", "Motivational", "Personal Branding", "Educational"]
)

if st.button("Generate Post"):
    if topic:
        post = generate_post(topic, tone)

        st.subheader("Generated LinkedIn Post")
        st.write(post)
    else:
        st.warning("Please enter a topic.")