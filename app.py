import tensorflow as tf
from flask import Flask, render_template, request
from transformers import AutoTokenizer, TFAutoModelForSequenceClassification

# Create a new web application
app = Flask(__name__)

# --- LOAD MODELS AT STARTUP ---
print("Loading models...")
# This is the path to the FOLDER you downloaded and unzipped
model_path = 'final_sentiment_model' 
model = TFAutoModelForSequenceClassification.from_pretrained(model_path)
print("Model loaded.")

# Load the BERT tokenizer
print("Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
print("Tokenizer loaded.")


# --- DEFINE APP ROUTES ---
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    user_text = request.form['text']

    # Prepare the input for the model
    inputs = tokenizer(user_text, return_tensors="tf", truncation=True, padding="max_length")

    # Get the model's raw output (logits)
    logits = model(inputs).logits

    # Get the predicted class ID (0 for Negative, 1 for Positive)
    predicted_class_id = int(tf.math.argmax(logits, axis=-1)[0])

    # Convert the ID to a human-readable label
    prediction = "Positive" if predicted_class_id == 1 else "Negative"

    # Show the result on a new page
    return render_template("result.html", review_text=user_text, prediction=prediction)