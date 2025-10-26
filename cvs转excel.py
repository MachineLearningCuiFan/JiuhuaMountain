import pandas as pd
import os

# 指定包含CSV文件的文件夹路径，替换为你实际的文件夹路径
csv_folder_path = 'dalian'
# 指定转换后Excel文件存放的文件夹路径，可按需修改
excel_folder_path = 'excel_files/'

# 如果目标Excel文件夹不存在，则创建它
if not os.path.exists(excel_folder_path):
    os.makedirs(excel_folder_path)

# 遍历CSV文件夹下的所有文件
for file in os.listdir(csv_folder_path):
    if file.endswith('.csv'):
        csv_file_path = os.path.join(csv_folder_path, file)
        # 构造对应的Excel文件名（保持原名，仅修改后缀）
        excel_file_name = os.path.splitext(file)[0] + '.xlsx'
        excel_file_path = os.path.join(excel_folder_path, excel_file_name)
        try:
            df = pd.read_csv(csv_file_path)
            df.to_excel(excel_file_path, index=False)
            print(f"已成功将 {file} 转换为 {excel_file_name}")
        except Exception as e:
            print(f"转换 {file} 时出现错误: {e}")