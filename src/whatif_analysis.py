# src/whatif_analysis.py
import numpy as np
from src.predictor import GradePredictor
class WhatIfAnalyzer:
    def __init__(self, predictor):
        self.predictor = predictor
        
    def analyze(self, features, stress_reduction_percent):
        """
        features: dict with keys: ساعات_مطالعه, ساعات_خواب, تعداد_تمرین, سطح_استرس, معدل_قبلی
        stress_reduction_percent: 0 to 50
        """
        current_stress = features['سطح_استرس']
        new_stress = current_stress * (1 - stress_reduction_percent / 100)
        new_features = features.copy()
        new_features['سطح_استرس'] = new_stress
        
        current_grade = self.predictor.predict(features)
        new_grade = self.predictor.predict(new_features)
        increase = new_grade - current_grade
        
        return {
            'current_grade': round(current_grade, 2),
            'new_grade': round(new_grade, 2),
            'increase': round(increase, 2),
            'new_stress': round(new_stress, 1)
        }