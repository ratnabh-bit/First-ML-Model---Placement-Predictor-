import streamlit as st
import pickle
import numpy as np

# Load the exported model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("Placement Prediction App")

# Example inputs (replace with your model's actual features)
feature_1 = st.number_input("Enter your CGPA", value=0.0)
feature_2 = st.number_input("Enter your IQ", value=0.0)

if st.button("Predict"):
    features = np.array([[feature_1, feature_2]])
    prediction = model.predict(features)
    if (prediction[0]==1):
        st.success(f"Placement Ho Jayega")
    else:
        st.error(f"Nahi Hoga Placement")
    
