import streamlit as st
st.title("mera pehla app")
name = st.text_input('apka naam')
if st.button('submit'):                    
 st.write(f"Hello,{name}")
st.write("welcome to my app")
st.markdown("</style>.stApp{background -color:#fpf2f6;}</style>",unsafe_allow_html=True)            
