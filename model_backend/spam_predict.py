import joblib
import sys
import pandas as pd


def predict(data):

    model = joblib.load("./models/spam_model/spam_model.pkl")
    pipeline = joblib.load("./models/spam_model/pipeline.pkl")

    data = sys.stdin.read().strip()

    mail_series = pd.Series([data])

    cleaned = pipeline.transform(mail_series)[0]

    prediction = model.predict(cleaned)[0]
    return prediction
