import joblib
import sys
import pandas as pd
import re
from sklearn.base import BaseEstimator, TransformerMixin
from text_cleaner import TextCleaner




def predict(data):

    

    model = joblib.load("./models/spam_model/spam_model.pkl")
    pipeline = joblib.load("./models/spam_model/pipeline.pkl")

    mail_series = pd.Series([data])

    cleaned = pipeline.transform(mail_series)[0]

    prediction = model.predict(cleaned)[0]
    return prediction
