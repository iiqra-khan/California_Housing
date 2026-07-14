import streamlit as st
import joblib
import numpy as np 

model = joblib.load('models/model.pkl')

st.title("house price predictor")


MedInc = st.slider("Median Income", 0.0, 15.0, 5.0)
HouseAge = st.slider("House Age", 0.0, 100.0, 10.0)
AveRooms = st.slider("Average Room Size", 0.0, 150.0, 20.0)
AveBedrms = st.slider("Bedroom Size", 0.0, 50.0, 20.0)
Population = st.slider("Population", 0.0, 150000.0, 100.0)
AveOccup = st.slider("Occupants", 0.0, 1500.0, 50.0)
Latitude = st.slider("Median Income", 30.0, 50.0, 5.0)
Longitude = st.slider("Median Income", -110.0, -130.0, 5.0)

import pandas as pd

input_df = pd.DataFrame({
    "MedInc": [MedInc],
    "HouseAge": [HouseAge],
    "AveRooms": [AveRooms],
    "AveBedrms": [AveBedrms],
    "Population": [Population],
    "AveOccup": [AveOccup],
    "Latitude": [Latitude],
    "Longitude": [Longitude]
})

prediction = model.predict(input_df)

if st.button("Predict"):
    pred = model.predict(input_df)
    st.success(f'Predicted Price is : ${pred[0]*100000: .2f}')