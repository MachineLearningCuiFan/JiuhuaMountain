import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 读取数据
df = pd.read_excel(r"D:\co_occurrence_matrix_filtered_without_location.xlsx", header=0, index_col=0)
df = df.apply(pd.to_numeric, errors='coerce')  # 关键：强制转换数据类型
df = df.fillna(0)

plt.figure(figsize=(20, 18))
sns.heatmap(
    df,
    cmap='plasma',  # 更换为 'plasma' 颜色映射
    linewidths=1,
    cbar_kws={'label': '共振强度', 'shrink':1},
    annot=True,
    annot_kws={'fontsize': 6, 'color': 'blue'},
    vmax=68,
    vmin=0
)
plt.title('关键词共振矩阵热图', fontsize=16, fontname='SimHei')
plt.xlabel('关键词', fontsize=12, fontname='SimHei')
plt.ylabel('关键词', fontsize=12, fontname='SimHei')
plt.xticks(rotation=45, fontsize=8, fontname='SimHei')
plt.yticks(rotation=0, fontsize=8, fontname='SimHei')
plt.show()
    