# main.py
import pandas as pd
from pycaret.classification import *
from sklearn.metrics import classification_report, accuracy_score

from read_data import load_and_prepare_data
from save_results import (
    save_feature_importance,
    save_test_predictions,
    plot_feature_importance
)

# ========================
# 1. 讀取資料
# ========================
FILE_PATH = "FTIR.xlsx"
data_T = load_and_prepare_data(FILE_PATH)

print("\n=== 整理後資料預覽 ===")
print(data_T.head())

# ========================
# 2. PyCaret 設定環境
# ========================
clf = setup(
    data=data_T,
    target='Label',
    normalize=True,
    transformation=True,
    fix_imbalance=True,
    fix_imbalance_method='SMOTE',
    session_id=42,
    train_size=0.8,
    verbose=False,
    fold=5,
    fold_shuffle=True
)

# ========================
# 3. 模型比較（F1-score）
# ========================
best_model = compare_models(sort='F1')

# ========================
# 4. finalize model
# ========================
final_model = finalize_model(best_model)

# ========================
# 5. 測試集預測
# ========================
test_predictions = predict_model(final_model)

print("\n=== 測試集預覽 ===")
print(test_predictions[['Label', 'prediction_label', 'prediction_score']].head())

# ========================
# 6. 整體效能
# ========================
y_true = test_predictions['Label']
y_pred = test_predictions['prediction_label']

print("\n=== 效能指標 ===")
print(classification_report(y_true, y_pred, target_names=['Normal', 'Butadiene']))
print(f"Accuracy：{accuracy_score(y_true, y_pred):.3f}")

# ========================
# 7. 特徵重要性
# ========================
try:
    feature_importance = pd.DataFrame(
        final_model.feature_importances_,
        index=data_T.columns.drop('Label'),
        columns=['Importance']
    ).sort_values(by='Importance', ascending=False)
except Exception:
    feature_importance = pd.DataFrame()
    print("⚠️ 此模型沒有 feature_importances_")

# ========================
# 8. 保存與輸出
# ========================
save_feature_importance(feature_importance)
save_test_predictions(test_predictions)
plot_feature_importance(feature_importance)

print("\n=== 完成 ===")
