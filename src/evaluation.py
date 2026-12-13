# src/evaluation.py
import pandas as pd
import numpy as np
from sklearn.metrics import classification_report, confusion_matrix
from src.stress_analyzer import StressAnalyzer
from src.predictor import GradePredictor
import logging

logging.basicConfig(level=logging.INFO)

def evaluate_models():
    # ارزیابی مدل تشخیص استرس
    stress_analyzer = StressAnalyzer()
    stress_analyzer.load_model()
    df_text = pd.read_csv("data/stress_text_dataset.csv", encoding='utf-8-sig')
    X_text = df_text['متن']
    y_true = df_text['برچسب']
    y_pred = stress_analyzer.pipeline.predict(X_text)
    
    logging.info("گزارش طبقه‌بندی مدل استرس:")
    print(classification_report(y_true, y_pred))
    
    # ارزیابی مدل پیش‌بینی نمره
    predictor = GradePredictor()
    predictor.load_model()
    df_main = pd.read_csv("data/dataset.csv", encoding='utf-8-sig')
    X = df_main[predictor.feature_names]
    y = df_main['نمره_امتحان']
    y_pred_grade = predictor.model.predict(X)
    
    from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
    mae = mean_absolute_error(y, y_pred_grade)
    rmse = np.sqrt(mean_squared_error(y, y_pred_grade))
    r2 = r2_score(y, y_pred_grade)
    
    logging.info(f"عملکرد مدل نمره: MAE={mae:.2f}, RMSE={rmse:.2f}, R²={r2:.2f}")
    
    # ذخیره نتایج در یک فایل متنی برای استفاده در گزارش
    with open("reports/evaluation_results.txt", "w", encoding="utf-8") as f:
        f.write("نتایج ارزیابی مدل‌ها\n")
        f.write("=====================\n")
        f.write(f"مدل تشخیص استرس:\n")
        f.write(classification_report(y_true, y_pred))
        f.write(f"\nمدل پیش‌بینی نمره:\n")
        f.write(f"MAE: {mae:.2f}\nRMSE: {rmse:.2f}\nR²: {r2:.2f}\n")