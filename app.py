import streamlit as st
import numpy as np

#title
st.title("Streamlit Application")
#application header
st.header("Demo")
#sub header
st.subheader("This is a subheader")
#text
st.text("Hello, welcome to the Streamlit app!")
st.write("This is a simple Streamlit application demonstrating various components.")
#markdown
st.markdown("### This is a markdown header")        
#caption
st.caption("This is a caption for additional context.")


#to take input from user
name=st.text_input("Enter your name:")
st.write("your name is:", name)

#to take number input from user
age=st.number_input("Enter your age:", 18,65,25)


gender=st.radio("Gender:", ["Male", "Female", "Other"])
dob=st.date_input("Date of Birth:")
hobbies=st.multiselect("Select your hobbies:", ["Reading", "Traveling", "Gaming", "Cooking", "Sports"])
submit=st.button("Submit")

#success message
st.success('This is a success message!', icon="✅")

#info message
st.info('This is an info message.', icon="ℹ️")

#warning message
st.warning('This is a warning message.', icon="⚠️")

#error message
st.error('This is an error message.', icon="❌")
#balloons
st.balloons()

import pandas as pd
df=pd.DataFrame({
    "Name":["Alice", "Bob", "Charlie"],
    "Age":[25,30,35],})
st.dataframe(df)

data=pd.DataFrame(
    {
    "Name":[name],
    "Age":[age],
    "Gender":[gender],
    "DOB":[dob],        
    "Hobbies":[", ".join(hobbies)]
},
    index=["Name", "Age", "Gender", "DOB", "Hobbies"]
)
st.table(data)

df = pd.DataFrame(np.random.randn(20, 3), columns=["a", "b", "c"])

st.line_chart(df)

scatter_data = pd.DataFrame({
    "X_values":[10,15,13,17,20,25,30,22,27,35],
    "Y_values":[100,120,115,130,150,170,160,180,200,220],
    "Category":["A","B","A","B","A","B","A","B","A","B"]
}
)
st.scatter_chart(scatter_data, x="X_values", y="Y_values", color="Category")