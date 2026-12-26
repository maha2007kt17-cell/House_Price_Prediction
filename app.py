import streamlit as st
import pickle
import pandas as pd

with open("house_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("columns.pkl", "rb") as f:
    columns = pickle.load(f)

st.title("House Price Prediction System")
st.write("Enter house details to predict the price.")

data = {}

for col in columns:
    data[col] = st.number_input(
        f"Enter {col}",
        value=0.0
    )

if st.button("Predict House Price"):
    input_data = pd.DataFrame([data])
    prediction = model.predict(input_data)
    st.success(f"Predicted House Price: {prediction[0]:,.2f}")