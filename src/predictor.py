# src/predictor.py
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os
import logging

logging.basicConfig(level=logging.INFO)

class GradePredictor:
    def __init__(self, model_path="models/grade_model.pkl"):
        self.model_path = model_path
        self.model = None
        self.feature_names = ['ساعات_مطالعه', 'ساعات_خواب', 'تعداد_تمرین', 'سطح_استرس', 'معدل_قبلی']
        
    def train(self, data_path="data/dataset.csv"):
        df = pd.read_csv(data_path, encoding='utf-8-sig')
        X = df[self.feature_names]
        y = df['نمره_امتحان']
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.model.fit(X_train, y_train)
        
        # ارزیابی
        y_pred = self.model.predict(X_test)
        mae = mean_absolute_error(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)
        
        logging.info(f"MAE: {mae:.2f}, RMSE: {rmse:.2f}, R²: {r2:.2f}")
        
        # cross-validation
        cv_scores = cross_val_score(self.model, X, y, cv=5, scoring='r2')
        logging.info(f"Cross-validation R²: {cv_scores.mean():.2f} (+/- {cv_scores.std():.2f})")
        
        # ذخیره مدل
        os.makedirs("models", exist_ok=True)
        joblib.dump(self.model, self.model_path)
        logging.info(f"مدل در {self.model_path} ذخیره شد.")
        
        # ذخیره اهمیت ویژگی‌ها برای گزارش
        importances = self.model.feature_importances_
        for name, imp in zip(self.feature_names, importances):
            logging.info(f"اهمیت {name}: {imp:.3f}")
        
    def load_model(self):
        self.model = joblib.load(self.model_path)
        
    def predict(self, features):
        if self.model is None:
            self.load_model()
        # features: dict or list
        if isinstance(features, dict):
            features = [features[name] for name in self.feature_names]
        return self.model.predict([features])[0]
    
    def get_feature_importance(self):
        if self.model is None:
            self.load_model()
        return dict(zip(self.feature_names, self.model.feature_importances_))

if __name__ == "__main__":
    predictor = GradePredictor()
    predictor.train()