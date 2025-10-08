# AI Sentiment Analysis Web App

A web application that uses a fine-tuned BERT model to perform real-time sentiment analysis on user-provided text. This project demonstrates an end-to-end machine learning workflow, from training a large language model to deploying it in a user-friendly web interface.

![Project Demo](https://github.com/ZeeVam/Sentiment-Analysis-WebApp/raw/main/demo.gif)

---

## Features
* **State-of-the-Art NLP Model:** Utilizes a fine-tuned BERT model for high-accuracy sentiment classification.
* **Interactive Web Interface:** A clean, modern user interface built with Flask allows for easy interaction with the model.
* **End-to-End Implementation:** Covers the full project lifecycle from model training in a cloud environment (Kaggle) to local deployment.

---

## Tech Stack
* **Backend:** Flask
* **Machine Learning:** TensorFlow, Keras, Hugging Face `transformers` & `datasets`
* **Frontend:** HTML5, CSS3

---

## How It Works
The application loads a pre-trained BERT model that has been fine-tuned on the IMDb movie review dataset for a sentiment classification task. When a user submits text, the Flask backend tokenizes the input, feeds it to the model, and interprets the output logits to determine if the sentiment is "Positive" or "Negative." The result is then rendered on a clean results page.

---

## Usage

**Note:** The trained model file is not included in this repository due to its large size. To run this application, you must first generate the model file.

**1. Train the Model:**
The model can be trained by running the included Kaggle notebook (`Final-Sentiment-Training.ipynb`). To reproduce the model, you would need to:
* Load the `imdb` dataset from Hugging Face `datasets`.
* Fine-tune a `bert-base-uncased` model for 2 epochs.
* Save the model using the `save_pretrained()` method, which creates a folder containing the `tf_model.h5` and `config.json` files.

**2. Run the Web App:**
* Place the saved model folder (e.g., `final_sentiment_model`) in the root of this project directory.
* Install the required libraries: `pip install -r requirements.txt`
* Run the Flask application: `flask run`

---
