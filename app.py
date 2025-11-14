import streamlit as st
import joblib

model = joblib.load('emotion_analysis.pkl')

st.set_page_config(page_title="Emotion Analysis", page_icon="😀")
st.title("Emotion Analysis")
st.write("Type a review below to check the emotion")

# User input
message = st.text_area("Message:", height=150)

# Predict button
label = ''
if st.button("Analyze"):
    if message:
        prediction = model.predict([message])[0]
        if prediction == 0:
            label = 'Anger'
        elif prediction == 1:
            label = 'Fear'
        elif prediction == 2:
            label = 'Happy'
        elif prediction == 3:
            label = 'Love'
        elif prediction == 4:
            label = 'Sadness'
        else:
            label = 'Unknown'
        st.success(f"Prediction: {label}")
    else:
        st.warning("Please enter a review.")