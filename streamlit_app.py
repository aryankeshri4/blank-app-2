import streamlit as st
st.title("mera pehla app")
name = st.text_input('apka naam')
if st.button('submit'):                    
 st.write(f"Hello,{name}")
