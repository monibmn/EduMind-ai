# app.py
import streamlit as st
import pandas as pd
import numpy as np
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.stress_analyzer import StressAnalyzer
from src.predictor import GradePredictor
from src.whatif_analysis import WhatIfAnalyzer
from src.recommendation_engine import RecommendationEngine
from src.visualization import Visualizer
import joblib

# تنظیم صفحه
st.set_page_config(page_title="EduMind AI", layout="wide")
st.title("🎓 EduMind AI – سامانه هوشمند تحلیل استرس و پیش‌بینی عملکرد تحصیلی")

# بارگذاری مدل‌ها
@st.cache_resource
def load_models():
    stress_analyzer = StressAnalyzer()
    stress_analyzer.load_model()
    grade_predictor = GradePredictor()
    grade_predictor.load_model()
    return stress_analyzer, grade_predictor

stress_analyzer, grade_predictor = load_models()
whatif = WhatIfAnalyzer(grade_predictor)
recommender = RecommendationEngine()

# ورودی‌های کاربر
col1, col2 = st.columns(2)

with col1:
    st.header("📋 اطلاعات تحصیلی")
    study_hours = st.number_input("ساعات مطالعه در روز", min_value=0.0, max_value=24.0, value=5.0, step=0.5)
    sleep_hours = st.number_input("ساعات خواب در شبانه‌روز", min_value=0.0, max_value=24.0, value=7.0, step=0.5)
    practice_count = st.number_input("تعداد تمرین حل شده در هفته", min_value=0, max_value=20, value=3, step=1)
    prev_gpa = st.number_input("معدل قبلی (از ۲۰)", min_value=0.0, max_value=20.0, value=15.0, step=0.1)
    
with col2:
    st.header("🧠 وضعیت روحی")
    user_text = st.text_area("احساس خود را توصیف کنید (به فارسی)", value="امروز کمی خسته هستم ولی استرس زیادی ندارم.")
    stress_reduction = st.slider("درصد کاهش استرس (برای تحلیل چه می‌شد اگر)", 0, 50, 20)

# تشخیص استرس از متن
if st.button("تحلیل کن!"):
    # تشخیص استرس
    stress_label, stress_score = stress_analyzer.predict(user_text)
    st.success(f"🔍 سطح استرس تشخیص داده شده: **{stress_label}** (نمره استرس: {stress_score})")
    
    # آماده سازی ویژگی‌ها برای پیش‌بینی
    features = {
        'ساعات_مطالعه': study_hours,
        'ساعات_خواب': sleep_hours,
        'تعداد_تمرین': practice_count,
        'سطح_استرس': stress_score,
        'معدل_قبلی': prev_gpa
    }
    
    # پیش‌بینی نمره فعلی
    current_grade = grade_predictor.predict(features)
    st.metric("نمره امتحان پیش‌بینی شده", f"{current_grade:.2f}")
    
    # تحلیل چه می‌شد اگر
    whatif_result = whatif.analyze(features, stress_reduction)
    whatif_result['reduction'] = stress_reduction
    st.info(f"📊 اگر استرس خود را {stress_reduction}% کاهش دهید، نمره شما به {whatif_result['new_grade']} افزایش می‌یابد. (افزایش {whatif_result['increase']})")
    
    # نمایش نمودار تاثیر کاهش استرس
    vis = Visualizer()
    vis.plot_whatif_effect(whatif_result)
    st.image("reports/figures/whatif_effect.png", caption="نمودار تاثیر کاهش استرس")
    
    # پیشنهادات شخصی‌سازی شده
    st.header("💡 پیشنهادات اختصاصی")
    recs = recommender.generate_recommendations(features, stress_label)
    for rec in recs:
        st.write(rec)
    
    # نمودار اهمیت ویژگی‌ها
    st.header("📈 اهمیت ویژگی‌ها در پیش‌بینی نمره")
    st.image("reports/figures/feature_importance.png", caption="نمودار اهمیت ویژگی‌ها")
    
    # نمودار تاثیر استرس
    st.header("📉 تاثیر استرس بر نمره")
    st.image("reports/figures/stress_impact.png", caption="رابطه استرس و نمره")

# اجرا: streamlit run app.py