import streamlit as st
from google import genai
client = genai.client()
task_input = st.text_input("read")
st.write(client.models.generate_content(model="gemini-2.5-flash", contents=task_input).text)
