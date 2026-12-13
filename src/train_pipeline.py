# src/train_pipeline.py
from src.stress_analyzer import StressAnalyzer
from src.predictor import GradePredictor
import logging

logging.basicConfig(level=logging.INFO)

def train_all():
    logging.info("شروع آموزش مدل تشخیص استرس...")
    stress_analyzer = StressAnalyzer()
    stress_analyzer.train()
    
    logging.info("شروع آموزش مدل پیش‌بینی نمره...")
    grade_predictor = GradePredictor()
    grade_predictor.train()
    
    logging.info("آموزش هر دو مدل با موفقیت پایان یافت.")

if __name__ == "__main__":
    train_all()