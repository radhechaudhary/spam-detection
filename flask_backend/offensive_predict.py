import joblib
import pandas as pd
from text_cleaner import TextCleaner

# Must redefine cleaner EXACTLY as training

def predict(data):

    # Load FULL pipeline (vectorizer + model)
    pipeline = joblib.load("./models/offensive_model/vulgar_chat_model.pkl")

    # Wrap input as Series
    input_series = pd.Series([data])

    # Predict
    prediction = pipeline.predict(input_series)[0]
    return prediction
