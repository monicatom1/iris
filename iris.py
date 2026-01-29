import streamlit as st
import pandas as pd 
import numpy as np
import pickle

with open("model.pkl", "rb") as f:
    model = pickle.load(f)


st.title("Iris Flower Species Prediction")
sepal_length = st.number_input("Sepal Length:",0.0, 10.0, 5.0)
sepal_width = st.number_input("Sepal Width:",0.0, 10.0, 3.5)
petal_length = st.number_input("Petal Length:",0.0, 10.0, 1.5)
petal_width = st.number_input("Petal Width:",0.0, 10.0, 0.2)    
predict_button = st.button("Predict Species")

if predict_button:
    input_data=pd.DataFrame(
        {
            "sepal_length":[sepal_length],
            "sepal_width":[sepal_width],
            "petal_length":[petal_length],
            "petal_width":[petal_width]
        }
    )
    prediction = model.predict(input_data)
    species = prediction[0]
    st.success(f"The predicted species is: {species}")