import streamlit as st
import google.generativeai as genai

genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])

st.title("Bullet Points to Product Pitch")

features = st.text_area("Enter product features (one per line)")

if st.button("Generate Pitch"):
    model = genai.GenerativeModel("gemini-2.5-flash")
    prompt = f"Turn these bullet points into a compelling product pitch: {features}"
    response = model.generate_content(prompt)
    st.write(response.text)