import streamlit as st
import pickle
import re

st.title("📰 Fake News Detection System")
st.write("Enter a news article below to check if it's REAL or FAKE.")

# Load model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
tfidf = pickle.load(open("tfidf.pkl", "rb"))

# Clean text
def clean(text):
    text = text.lower()
    text = re.sub(r"http\S+", " ", text)
    text = re.sub(r"[^a-zA-Z ]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text

text_input = st.text_area("Enter News Text Here")

if st.button("Predict"):
    cleaned = clean(text_input)
    vector = tfidf.transform([cleaned])
    result = model.predict(vector)[0]

    if result == 1:
        st.success("✔ This is REAL News")
    else:
        st.error("✖ This is FAKE News")
