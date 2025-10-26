import requests
import json
import csv
import os

postUrl = "https://m.ctrip.com/restapi/soa2/13444/json/getCommentCollapseList"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0"
}
urls = [
    ['10542350', '九华山'],
    ['99527', '五台山'],
    ['93331', '普陀山'],
    ['91796', '峨眉山']
]
CommenttagId = [
    ['0', '全部'],
    ['-11', '好评'],
    ['-22', '消费后评价'],
    ['-12', '差评']
]

# 封装请求数据的生成函数
def generate_data(page_index, comment_tag_id, poi_id):
    return {
        "arg": {
            "channelType": 2,
            "collapseType": 0,
            "commentTagId": comment_tag_id,
            "pageIndex": page_index,
            "pageSize": 10,
            "poiId": poi_id,
            "sourceType": 1,
            "sortType": 3,
            "starType": 0
        },
        "head": {
            "cid": "09031069112760102754",
            "ctok": "",
            "cver": "1.0",
            "lang": "01",
            "sid": "8888",
            "syscode": "09",
            "auth": "",
            "xsid": "",
            "extension": []
        }
    }

# 主爬取逻辑
for id in urls:
    print("正在爬取景点：", id[1])
    for tagId in CommenttagId:
        data_pre = generate_data(1, tagId[0], id[0])
        try:
            # 发送请求获取总评论数
            response = requests.post(postUrl, data=json.dumps(data_pre), headers=headers)
            html = response.json()
            # 确定总页数
            total_count = html['result']['totalCount']
            total_page = total_count // 10
            if total_page > 300:
                total_page = 300
            print("总页数:", total_page, "爬取中")
            # 创建写入 csv 文件
            path = f'./scenic_comments/{id[1]}_{tagId[1]}.csv'
            if not os.path.exists('./scenic_comments/'):
                os.makedirs('./scenic_comments/')
            xuhao = 0
            with open(path, 'w', newline='', encoding='utf-8') as f:
                file = csv.writer(f)
                file.writerow(['序号', '景区ID', '景区名称', '评论', '日期', '得分'])
                for page in range(1, total_page + 1):
                    data = generate_data(page, tagId[0], id[0])
                    try:
                        response = requests.post(postUrl, data=json.dumps(data), headers=headers)
                        html = response.json()
                        for item in html['result']['items']:
                            result0 = item['content']
                            # 提取评论日期
                            result1 = item.get('publishTime', '')
                            result2 = item['score']
                            file.writerow([xuhao, id[0], id[1], result0, result1, result2])
                            print([xuhao, id[0], f"{id[1]}_{tagId[1]}", result0, result1, result2])
                            xuhao += 1
                    except requests.RequestException as e:
                        print(f"请求出现异常: {e}")
                        continue
                    except json.JSONDecodeError as e:
                        print(f"JSON解析出现异常: {e}")
                        continue
        except requests.RequestException as e:
            print(f"请求出现异常: {e}")
            continue
        except json.JSONDecodeError as e:
            print(f"JSON解析出现异常: {e}")
            continue
        print(f"{id[1]} {tagId[1]} 爬取完成")