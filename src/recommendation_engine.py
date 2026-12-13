# src/recommendation_engine.py
import numpy as np
import pandas as pd

class RecommendationEngine:
    def __init__(self, data_path="data/dataset.csv"):
        self.df = pd.read_csv(data_path, encoding='utf-8-sig')
        
    def generate_recommendations(self, features, stress_level_label):
        """
        features: dict شامل ویژگی‌های فعلی کاربر
        stress_level_label: 'استرس کم', 'استرس متوسط', 'استرس زیاد'
        """
        study_hours = features['ساعات_مطالعه']
        sleep_hours = features['ساعات_خواب']
        practice = features['تعداد_تمرین']
        stress = features['سطح_استرس']
        prev_gpa = features['معدل_قبلی']
        
        # تحلیل وضعیت فعلی
        recs = []
        
        # مطالعه
        if study_hours < 4:
            recs.append("✅ ساعات مطالعه شما پایین است. پیشنهاد می‌کنیم حداقل ۵ ساعت در روز مطالعه کنید.")
        elif study_hours > 9:
            recs.append("⚠️ ساعات مطالعه بالا ممکن است منجر به فرسودگی شود. سعی کنید بین مطالعه و استراحت تعادل برقرار کنید.")
        else:
            recs.append("👍 میزان مطالعه شما مناسب است.")
        
        # خواب
        if sleep_hours < 6:
            recs.append("😴 کمبود خواب روی عملکرد و استرس تاثیر منفی دارد. سعی کنید حداقل ۷ ساعت بخوابید.")
        elif sleep_hours > 9:
            recs.append("💤 خواب زیاد ممکن است نشانه خستگی یا بی‌برنامگی باشد. برنامه منظم داشته باشید.")
        else:
            recs.append("🕒 خواب شما در محدوده مناسب است.")
        
        # تمرین
        if practice < 2:
            recs.append("📝 تعداد تمرینات شما کم است. حل تمرین بیشتر به تثبیت یادگیری کمک می‌کند.")
        elif practice > 7:
            recs.append("🎯 تمرین زیاد خوب است، اما مراقب تعادل با سایر فعالیت‌ها باشید.")
        
        # استرس
        if stress_level_label == 'استرس زیاد':
            recs.append("🧘 سطح استرس شما بالاست. تمرینات تنفس عمیق، مدیتیشن و ورزش منظم توصیه می‌شود.")
            recs.append("📞 در صورت نیاز، با مشاور مدرسه صحبت کنید.")
        elif stress_level_label == 'استرس متوسط':
            recs.append("⚖️ استرس شما متوسط است. می‌توانید با مدیریت زمان و تکنیک‌های آرام‌سازی آن را کاهش دهید.")
        
        # برنامه هفتگی پیشنهادی
        recs.append("\n📅 **برنامه پیشنهادی هفتگی:**")
        recs.append("   - روزانه ۵-۶ ساعت مطالعه مفید")
        recs.append("   - ۷-۸ ساعت خواب")
        recs.append("   - ۳۰ دقیقه ورزش یا پیاده‌روی")
        recs.append("   - حل حداقل ۳ تمرین در هر درس")
        recs.append("   - ۱۰ دقیقه مدیتیشن قبل از خواب")
        
        # توصیه اختصاصی برای کاهش استرس
        if stress > 70:
            recs.append("🧘‍♂️ تمرین ویژه کاهش استرس: روزی ۱۵ دقیقه نفس عمیق بکشید و به موسیقی آرامش‌بخش گوش دهید.")
        
        return recs