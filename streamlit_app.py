import streamlit as st
st.title("welcome my friend")
name = st.text_input('apka naam')
if st.button('submit'):                    
 st.write(f"Hello,{name}")
st.write("welcome to my app")
