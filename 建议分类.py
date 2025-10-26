import pandas as pd
import matplotlib
matplotlib.use('TkAgg')  # 尝试指定绘图后端
import matplotlib.pyplot as plt

# Excel文件路径
file_path = r"C:\Users\35073\Desktop\九华山.xlsx"

# 读取Excel文件
try:
    df = pd.read_excel(file_path)
except FileNotFoundError:
    print(f"文件 {file_path} 不存在，请检查路径是否正确。")
    exit()
except Exception as e:
    print(f"读取文件时出现错误：{e}")
    exit()

# 假设包含建议的列名为'建议'，请根据实际情况修改
suggestion_column_name = '建议'

# 定义更细的分类映射字典
categories = {
    "文化体验 - 宗教文化": "C1",
    "文化体验 - 艺术文化": "C2",
    "设施与服务 - 交通设施": "F1",
    "设施与服务 - 住宿服务": "F2",
    "设施与服务 - 餐饮服务": "F3",
    "设施与服务 - 票务服务": "F4",
    "营销与推广 - 线上推广": "M1",
    "生态保护 - 自然环境": "E1",
}

# 定义每个分类对应的关键词字典，补充关键词
category_keywords = {
    "C1": ["佛教文化", "禅修课程", "地藏文化", "寺庙活动", "宗教仪式", "禅修", "抄经", "佛学讲座", "地藏王菩萨道场", "佛教", "地藏", "菩萨", "信徒", "礼佛", "拜佛", "宗教", "香火", "朝圣", "开光", "寺庙", "寺院",
           "道场", "和尚", "罗汉", "高僧", "佛国", "许愿", "还愿", "佛学", "宗教类", "佛教文化体验", "佛教文化展览", "佛教音乐会", "诵经", "佛事活动", "高僧讲法", "放生活动", "法会", "佛塔参观"],
    "C2": ["艺术展览", "艺术", "展览", "工艺品", "手工艺品", "表演", "文学", "古建筑", "美学", "诗歌", "文化讲座", "书法绘画", "雕塑展示", "摄影展览", "艺术表演", "音乐会演出", "戏剧表演", "民间艺术展示"],
    "F1": ["交通", "路线", "线路", "大巴", "大巴车", "班车", "车辆", "公交", "巴士", "索道", "缆车", "电梯", "停车场", "停车位", "接驳", "接驳车", "直达", "步行", "徒步", "登山", "栈道"
           , "行车", "驾驶", "出行", "公路", "道路", "导航", "路标", "标识", "指示牌", "停靠", "站台", "站点", "租车", "共享单车", "缆车", "索道", "停车场", "大巴", "直达班车", "接驳车", "高铁接驳服务", "景区内交通", "观光车", "自行车租赁", "电瓶车", "游船", "摆渡车", "停车场引导"],
    "F2": ["宾馆", "住宿", "酒店", "宾馆", "民宿", "房间", "度假", "过夜", "酒店", "民宿", "特色民宿", "高端民宿", "客栈", "度假村", "青年旅社", "主题酒店", "温泉酒店", "民宿服务质量"],
    "F3": ["餐饮", "美食街", "餐厅", "农家乐体验", "山上餐饮", "小吃摊", "西餐厅", "中餐厅", "自助餐", "素食餐厅", "特色美食", "餐饮卫生"],
    "F4": ["票务系统", "购票", "门票", "套票", "联票", "车票", "道票", "上票", "通票", "票价", "售票", "取票", "验票", "预约", "预订", "购票点", "门票优惠", "线上购票", "多日联票", "优惠套票", "年卡", "季卡", "月票", "团购票", "学生票", "老年票", "军人票"],
    "M1": ["网络宣传", "推广", "宣传", "线上", "网络", "APP", "数字化", "电商", "在线", "营销", "知名度", "品牌", "分享", "互动", "社交", "口碑", "广告", "网红打卡", "社交媒体推广", "线上营销", "搜索引擎推广", "短视频推广", "直播带货", "网红打卡", "线上活动", "旅游博主推荐"],
    "E1": ["环保", "空气质量", "自然景观保护", "生态旅游项目", "自然", "生态", "环保", "自然环境", "空气", "森林", "气候", "云雾", "云海", "雪景", "雾凇", "动物", "植物", "动植物", "地质", "山间", "山上", "山下", "垃圾分类", "污水处理", "植被保护", "野生动物保护", "水土保持", "生态修复"]
}

# 初始化存储分类建议的字典
classified_suggestions = {}
for category in categories.keys():
    classified_suggestions[category] = []

# 用于统计每条建议出现次数的字典
suggestion_counts = {}

# 用于统计每一类建议出现次数的字典
category_occurrence_counts = {category: 0 for category in categories.keys()}

# 遍历每一行数据
for index, row in df.iterrows():
    # 获取该行包含建议的单元格内容
    suggestions_text = row[suggestion_column_name]
    if pd.notnull(suggestions_text):
        # 按换行符等分隔符将单元格内容拆分成多条建议
        suggestions = suggestions_text.split('\n')
        for single_suggestion in suggestions:
            single_suggestion = single_suggestion.strip()  # 去除建议前后的空白字符
            if single_suggestion:
                assigned_category = None
                for category_code, keywords in category_keywords.items():
                    for keyword in keywords:
                        if keyword.lower() in single_suggestion.lower():
                            assigned_category = category_code
                            break
                    if assigned_category:
                        break
                if assigned_category:
                    uppercase_assigned_category = assigned_category.upper()
                    if uppercase_assigned_category in categories.values():
                        for cat_name, cat_code in categories.items():
                            if cat_code == uppercase_assigned_category:
                                target_category = cat_name
                                code = f"{assigned_category}-{len(classified_suggestions[target_category]) + 1:02}"
                                # 检查当前建议是否已存在于该分类下
                                is_duplicate = False
                                for existing_code, existing_suggestion in classified_suggestions[target_category]:
                                    if existing_suggestion == single_suggestion:
                                        is_duplicate = True
                                        break
                                if not is_duplicate:
                                    classified_suggestions[target_category].append((code, single_suggestion))
                                    # 统计建议出现次数
                                    if single_suggestion not in suggestion_counts:
                                        suggestion_counts[single_suggestion] = 1
                                    else:
                                        suggestion_counts[single_suggestion] += 1
                                # 统计每一类建议出现次数
                                category_occurrence_counts[target_category] += 1
                                break
                    else:
                        print(f"警告：分类代码 {assigned_category} 不匹配，建议：{single_suggestion}")

# 输出每个分类下的建议及出现次数
for category, suggestions_with_codes in classified_suggestions.items():
    print(f"{category}:")
    for code, suggestion in suggestions_with_codes:
        print(f"  {code}: {suggestion}，出现次数：{suggestion_counts[suggestion]}")

# 输出每一类建议出现的次数
print("每一类建议出现的次数统计：")
for category, count in category_occurrence_counts.items():
    print(f"{category} 出现的次数为: {count}")

# 绘制柱状图
plt.figure(figsize=(10, 6))  # 设置图形大小
categories_list = list(category_occurrence_counts.keys())
counts = list(category_occurrence_counts.values())

# 调整plt.bar函数参数顺序，移除错误使用的fontname参数
plt.bar(categories_list, counts) 
plt.xticks(ticks=range(len(categories_list)), labels=categories_list, fontname='SimHei', rotation=45)  
plt.xlabel('建议类别', fontname='SimHei')  # 设置横轴标题为中文，并指定字体
plt.ylabel('出现次数', fontname='SimHei')
plt.title('各类建议出现次数统计图', fontname='SimHei')  # 指定标题字体
plt.xticks(rotation=45)  # 旋转x轴标签，防止标签重叠

# 拆分语句解决语法错误，给柱状图添加数值标签，并设置字体
bars = plt.bar(categories_list, counts)
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height, str(height),
             ha='center', va='bottom', fontname='SimHei')

plt.tight_layout()  # 自动调整子图参数，使之填充整个图像区域
plt.show()