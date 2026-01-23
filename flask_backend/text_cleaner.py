
from sklearn.base import BaseEstimator

from sklearn.base import TransformerMixin   
import re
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