# src/visualization.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import logging
from src.predictor import GradePredictor

# تنظیم فونت فارسی (در صورت وجود فونت مناسب در سیستم)
plt.rcParams['font.family'] = 'B Nazanin'  # در ویندوز معمولاً
# اگر فونت موجود نبود، می‌توان از fallback استفاده کرد
plt.rcParams['axes.unicode_minus'] = False

logging.basicConfig(level=logging.INFO)

class Visualizer:
    def __init__(self, output_dir="reports/figures"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
    def plot_distributions(self, data_path="data/dataset.csv"):
        df = pd.read_csv(data_path, encoding='utf-8-sig')
        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        axes = axes.flatten()
        for i, col in enumerate(df.columns):
            sns.histplot(df[col], kde=True, ax=axes[i])
            axes[i].set_title(f'توزیع {col}')
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/distributions.png", dpi=150)
        plt.close()
        logging.info("نمودار توزیع ویژگی‌ها ذخیره شد.")
        
    def plot_correlation_heatmap(self, data_path="data/dataset.csv"):
        df = pd.read_csv(data_path, encoding='utf-8-sig')
        plt.figure(figsize=(10, 8))
        corr = df.corr()
        sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", 
                    xticklabels=corr.columns, yticklabels=corr.columns)
        plt.title("همبستگی بین ویژگی‌ها")
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/correlation_heatmap.png", dpi=150)
        plt.close()
        logging.info("نمودار همبستگی ذخیره شد.")
        
    def plot_feature_importance(self, predictor):
        importance = predictor.get_feature_importance()
        plt.figure(figsize=(8, 6))
        names = list(importance.keys())
        values = list(importance.values())
        plt.barh(names, values, color='skyblue')
        plt.xlabel("اهمیت")
        plt.title("اهمیت ویژگی‌ها در پیش‌بینی نمره")
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/feature_importance.png", dpi=150)
        plt.close()
        logging.info("نمودار اهمیت ویژگی‌ها ذخیره شد.")
        
    def plot_stress_impact(self, data_path="data/dataset.csv"):
        df = pd.read_csv(data_path, encoding='utf-8-sig')
        plt.figure(figsize=(10, 6))
        sns.scatterplot(x='سطح_استرس', y='نمره_امتحان', data=df, alpha=0.6)
        sns.regplot(x='سطح_استرس', y='نمره_امتحان', data=df, scatter=False, color='red')
        plt.title("تاثیر سطح استرس بر نمره امتحان")
        plt.xlabel("سطح استرس")
        plt.ylabel("نمره امتحان")
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/stress_impact.png", dpi=150)
        plt.close()
        logging.info("نمودار تاثیر استرس ذخیره شد.")
        
    def plot_whatif_effect(self, whatif_result):
        """نمودار مقایسه نمره فعلی و جدید برای یک سناریو"""
        labels = ['نمره فعلی', 'نمره پس از کاهش استرس']
        values = [whatif_result['current_grade'], whatif_result['new_grade']]
        plt.figure(figsize=(6, 5))
        plt.bar(labels, values, color=['gray', 'green'])
        plt.ylabel("نمره")
        plt.title(f"تاثیر کاهش {whatif_result.get('reduction', 0)}% استرس")
        for i, v in enumerate(values):
            plt.text(i, v + 0.2, str(v), ha='center')
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/whatif_effect.png", dpi=150)
        plt.close()
        logging.info("نمودار تحلیل چه می‌شد اگر ذخیره شد.")