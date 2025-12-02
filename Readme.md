# FTIR Butadiene Leakage Classification Project

# This project uses **PyCaret** to classify FTIR (Fourier Transform Infrared Spectroscopy) data into `Normal` or `Butadiene`, and analyzes the importance of each wavelength.
## 🔹 Project Features
## 🔹 專案功能

1. **Data Loading and Preparation**
   - Automatically load FTIR Excel files.
   - Transpose the data and generate labels (`Normal` / `Butadiene`) based on sample names.

2. **Automated Modeling**
   - Compare multiple classification models using PyCaret.
   - Rank models by **F1-score**, focusing on `Butadiene` detection.
   - Automatically balance data using **SMOTE**.

3. **Model Evaluation**
   - Output test set predictions.
   - Provide overall metrics: Accuracy, Precision, Recall, F1-score.
   - Visualize feature importance (Top 20 wavelengths).


4. **Result Export**
   - Excel files:
     - Feature importance → `FTIR_Butadiene_Feature_Importance.xlsx`
     - Test predictions → `FTIR_Butadiene_TestPredictions.xlsx`
