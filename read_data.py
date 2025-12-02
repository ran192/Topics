# read_data.py
import pandas as pd

def load_and_prepare_data(file_path):
    """讀取 FTIR Excel 檔並整理成可用格式"""
    data = pd.read_excel(file_path)

    # 設定第一欄為 index
    data = data.set_index(data.columns[0])
    data_T = data.T

    # 依名稱決定 Label
    data_T['Label'] = [
        'Normal' if str(name).startswith('N') else 'Butadiene'
        for name in data_T.index
    ]

    return data_T
