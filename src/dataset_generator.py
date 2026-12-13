# src/dataset_generator.py
import numpy as np
import pandas as pd
import os
import logging
from sklearn.datasets import make_regression

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def generate_main_dataset(n_samples=500, random_state=42):
    """تولید دیتاست اصلی با همبستگی‌های واقعی"""
    np.random.seed(random_state)
    
    # تولید ویژگی‌ها با توزیع واقعی
    study_hours = np.random.normal(5, 2, n_samples).clip(0, 12)
    sleep_hours = np.random.normal(7, 1.5, n_samples).clip(4, 10)
    practice_count = np.random.poisson(3, n_samples).clip(0, 10)
    stress_level = np.random.normal(50, 20, n_samples).clip(0, 100)
    previous_gpa = np.random.normal(15, 3, n_samples).clip(0, 20)
    
    # ایجاد نمره امتحان با روابط منطقی
    # نمره پایه = 10 + 0.5*study_hours + 0.3*sleep_hours + 0.4*practice_count - 0.1*stress_level + 0.3*previous_gpa + نویز
    exam_grade = (10 +
                  0.5 * study_hours +
                  0.3 * sleep_hours +
                  0.4 * practice_count -
                  0.1 * stress_level +
                  0.3 * previous_gpa +
                  np.random.normal(0, 2, n_samples))
    
    # اطمینان از محدوده 0 تا 20
    exam_grade = exam_grade.clip(0, 20)
    
    data = pd.DataFrame({
        'ساعات_مطالعه': study_hours.round(1),
        'ساعات_خواب': sleep_hours.round(1),
        'تعداد_تمرین': practice_count.astype(int),
        'سطح_استرس': stress_level.round(1),
        'معدل_قبلی': previous_gpa.round(2),
        'نمره_امتحان': exam_grade.round(2)
    })
    
    # بررسی همبستگی‌ها (برای اطمینان)
    logging.info("همبستگی بین ویژگی‌ها:")
    logging.info(data.corr()['نمره_امتحان'].sort_values(ascending=False))
    
    return data

def generate_text_dataset(n_samples=200, random_state=42):
    """تولید دیتاست متنی فارسی برای تشخیص استرس"""
    np.random.seed(random_state)
    
    # جملات نمونه برای هر سطح استرس
    low_stress_phrases = [
        "احساس آرامش می‌کنم", "همه چیز خوب پیش می‌ره", "خوشحالم", "انرژی کافی دارم",
        "امروز روز خوبیه", "تمرکزم بالاست", "نگرانی خاصی ندارم", "با انگیزه هستم"
    ]
    medium_stress_phrases = [
        "کمی استرس دارم", "نمی‌دونم چطور باید ادامه بدم", "خسته‌ام ولی ادامه می‌دم",
        "فشار کار زیاده", "یه کم نگرانم", "حواسم پرته", "احساس خستگی می‌کنم"
    ]
    high_stress_phrases = [
        "کاملاً مضطربم", "دیگه طاقت ندارم", "استرس شدید دارم", "نمیتونم تمرکز کنم",
        "از شدت استرس خوابم نمی‌بره", "احساس خفگی می‌کنم", "همش نگران نمره‌هامم"
    ]
    
    labels = []
    texts = []
    for _ in range(n_samples):
        level = np.random.choice(['کم', 'متوسط', 'زیاد'], p=[0.3, 0.4, 0.3])
        if level == 'کم':
            phrase = np.random.choice(low_stress_phrases)
            label = 'استرس کم'
        elif level == 'متوسط':
            phrase = np.random.choice(medium_stress_phrases)
            label = 'استرس متوسط'
        else:
            phrase = np.random.choice(high_stress_phrases)
            label = 'استرس زیاد'
        # اضافه کردن تنوع با ترکیب کلمات
        texts.append(phrase + " " + np.random.choice(["", "امروز", "این روزا"]))
        labels.append(label)
    
    # نمره عددی استرس (برای مدل رگرسیون احتمالی)
    stress_score = [{'استرس کم': 20, 'استرس متوسط': 55, 'استرس زیاد': 85}[l] + np.random.randint(-10, 10) for l in labels]
    stress_score = np.clip(stress_score, 0, 100)
    
    df = pd.DataFrame({
        'متن': texts,
        'برچسب': labels,
        'نمره_استرس': stress_score
    })
    return df

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    main_df = generate_main_dataset()
    main_df.to_csv("data/dataset.csv", index=False, encoding='utf-8-sig')
    text_df = generate_text_dataset()
    text_df.to_csv("data/stress_text_dataset.csv", index=False, encoding='utf-8-sig')
    logging.info("دیتاست‌ها با موفقیت در پوشه data ذخیره شدند.")