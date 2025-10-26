import pandas as pd
from openai import OpenAI

# 读取 Excel 文件
file_path = r"C:\Users\35073\Desktop\九华山.xlsx"
df = pd.read_excel(file_path)

# 获取第四列数据
fourth_columns = df.iloc[:, 3]

# 初始化存储建议的列表
suggestions = []

# 创建 OpenAI 客户端
client = OpenAI(api_key="sk-4703a316cc864ce3b0d042c0158e271d", base_url="https://api.deepseek.com")

# 遍历第四列的每条评论
for fourth_column in fourth_columns:
    try:
        # 调用 OpenAI API 获取建议
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "这是一条关于九华山风景区的评论，请根据该评论内容给九华山发展提供3条最主要的商业建议，每条建议30字以内。"},
                {"role": "user", "content": fourth_column},
            ],
            stream=False
        )
        # 提取建议内容
        suggestion = response.choices[0].message.content
        suggestions.append(suggestion)
    except Exception as e:
        print(f"处理评论时出错: {e}")
        suggestions.append(None)

# 将建议添加到 DataFrame 作为新列
df['建议'] = suggestions

# 将更新后的 DataFrame 保存回 Excel 文件
df.to_excel(file_path, index=False)

print("建议已成功添加到原 Excel 文件的后面。")    