import streamlit as st
import google.genai as genai
client = genai.Client()
task_input = st.text_input("read")
st.write(client.models.generate_content(model="gemini-2.5-flash", contents=task_input).text)
