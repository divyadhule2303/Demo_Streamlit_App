import streamlit as st
import pandas as pd
import numpy as np

st.title("Hello streamlit")
st.write(":streamlit: This is your first streamlit app")
st.text("Let's get started")

#conditional logic with widgets
name = st.text_input("Enter your name:")
if st.button("Greet"):
    st.success(f"Hello, {name}")

#displaying data and charts
df = pd.DataFrame(np.random.randn(10,2), columns = ['A','B'])
st.line_chart(df)
st.bar_chart(df)

#media layout and advance widget
st.sidebar.title("Navigation")
st.image("https://sl.bing.net/dRCWVtVk5aC",caption = "Sample image")
st.video("https://youtu.be/yKTEC1Y5bEQ?si=OoUXrLRUnCGbkGIm")

#uploading files and chaching topics
upload_file = st.file_uploader("Upload a csv",type='csv')
if upload_file:
    df = pd.read_csv(upload_file)
    st.dataframe(df)
    
st.title("Text and Markdown Demo")
st.header("This is a Header")
st.subheader("This is a subheader")
st.markdown("**Bold**, *Italic*, 'Code', [Link](http://streamlit.io)")
st.code('for i in range(5): print(i)', language = "python")



with st.form("Login form"):
   username=st.text_input("Username")
   password=st.text_input("password" , type="password")
   submitted= st.form_submit_button("Login")
   if submitted:
       st.success(f"welcome, {username}!")













