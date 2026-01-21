import re
import joblib
import json
import sys
from sklearn.base import BaseEstimator, TransformerMixin
import pandas as pd

class TextCleaner(BaseEstimator, TransformerMixin):
    def __init__(self):
        pass
    
    def fit(self, X, y=None):
        return self
    
    def transform(self, X):
        return X.apply(self.clean_text)
    
    def clean_text(self, text):
        text = text.lower()
        text = re.sub(r"http\S+|www\S+", "", text)
        text = re.sub(r"\d+", "", text)
        text = re.sub(r"[^\w\s]", "", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text

model = joblib.load("./models/spam_model/hate_model.pkl")
pipeline = joblib.load("./models/spam_model/pipeline.pkl")

data = sys.stdin.read().strip()

mail_series = pd.Series([data])

cleaned = pipeline.transform(mail_series)[0]

prediction = model.predict(cleaned)[0]
print(prediction)
