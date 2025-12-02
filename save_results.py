# save_results.py
import pandas as pd
import matplotlib.pyplot as plt

def save_feature_importance(feature_importance, filename="FTIR_Butadiene_Feature_Importance.xlsx"):
    """儲存特徵重要性為 Excel"""
    if not feature_importance.empty:
        feature_importance.to_excel(filename)
        print(f"已儲存：{filename}")

def save_test_predictions(test_predictions, filename="FTIR_Butadiene_TestPredictions.xlsx"):
    """儲存預測結果"""
    test_predictions.to_excel(filename)
    print(f"已儲存：{filename}")

def plot_feature_importance(feature_importance, top_k=20):
    """繪製波長重要性 Top 20"""
    if not feature_importance.empty:
        plt.figure(figsize=(10, 6))
        feature_importance.head(top_k).plot(kind='bar')
        plt.title('FTIR 丁二烯洩漏分類 - 波長重要性 (Top 20)')
        plt.ylabel('Importance')
        plt.xlabel('Wavelength')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
