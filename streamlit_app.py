import streamlit as st
st.title("welcome my friend")
name = st.text_input('apka naam')
if st.button('submit'):                    
 st.write(f"Hello,{name}")
st.write("welcome to my app")
st.markdown('<style>.stApp{color:#333333;}</style>,unsafe_allow_html=True
