# src/stress_analyzer.py
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib
import os
import logging

logging.basicConfig(level=logging.INFO)

class StressAnalyzer:
    def __init__(self, model_path="models/stress_model.pkl"):
        self.model_path = model_path
        self.pipeline = None
        
    def train(self, data_path="data/stress_text_dataset.csv"):
        df = pd.read_csv(data_path, encoding='utf-8-sig')
        X = df['متن']
        y = df['برچسب']  # سه کلاس: استرس کم, متوسط, زیاد
        
        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=500, ngram_range=(1,2))),
            ('clf', LogisticRegression(max_iter=1000, random_state=42))
        ])
        self.pipeline.fit(X, y)
        logging.info("مدل تشخیص استرس آموزش داده شد.")
        
        # ذخیره مدل
        os.makedirs("models", exist_ok=True)
        joblib.dump(self.pipeline, self.model_path)
        logging.info(f"مدل در {self.model_path} ذخیره شد.")
        
    def load_model(self):
        self.pipeline = joblib.load(self.model_path)
        
    def predict(self, text):
        if self.pipeline is None:
            self.load_model()
        label = self.pipeline.predict([text])[0]
        # تبدیل برچسب به نمره عددی
        score_map = {'استرس کم': 20, 'استرس متوسط': 55, 'استرس زیاد': 85}
        score = score_map[label]
        return label, score

if __name__ == "__main__":
    analyzer = StressAnalyzer()
    analyzer.train()