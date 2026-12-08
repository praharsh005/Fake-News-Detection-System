# 📰 Fake News Detection System
  •Python •Machine Learning •NLP


This project is a Machine Learning application that detects whether a news article is **REAL** or **FAKE**. It uses Natural Language Processing (NLP) techniques and a **Logistic Regression** model.

## 🚀 Features
* **High Accuracy:** The model achieves ~98.6% accuracy.
* **Text Processing:** Cleans URLs and special characters.
* **TF-IDF Vectorization:** Converts text to numerical format (max 5000 features).
* **Web Interface:** Built with Streamlit for instant prediction.

## 📂 Project Structure
* `train_model.py`: Script to clean data and train the model.
* `app.py`: Streamlit application for the user interface.
* `Fake.csv` & `True.csv`: Required dataset files.  https://www.kaggle.com/datasets/clmentbisaillon/fake-and-real-news-dataset
* `model.pkl` & `tfidf.pkl`: Generated model files.

## ⚡ How to Run
1.  **Install Dependencies:**
    `pip install -r requirements.txt`
2.  **Train the Model:**
    `python train_model.py`
    *(Note: Close the confusion matrix graph to finish saving the model)*
3.  **Run the App:**
    `streamlit run app.py`
