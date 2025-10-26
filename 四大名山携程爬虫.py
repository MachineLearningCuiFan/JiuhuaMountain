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

for id in urls:
    print("正在爬取景点：", id[1])
    # 通过返回值判断总评论数，每页9条，计算出总页数，对大于2000条的数据只爬取两千条
    for tagId in CommenttagId:
        data_pre = {
            "arg": {
                "channelType": 2,
                "collapseType": 0,
                "commentTagId": tagId[0],
                "pageIndex": 1,
                "pageSize": 10,
                "poiId": id[0],
                "sourceType": 1,
                "sortType": 3,
                "starType": 0
            },
            "head": {
                "cid": "09031160111241278703",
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
        try:
            html = requests.post(postUrl, data=json.dumps(data_pre), headers=headers).text
            html = json.loads(html)
            # 确定总页数总页数
            total_page = int(html['result']['totalCount'] // 10)
            if total_page > 300:
                total_page = 300
            # 遍历查询评论
            print("总页数:", total_page, "爬取中")
            # 创建写入csv文件
            path = './dalian/' + str(id[1] + tagId[1]) + '.csv'
            if not os.path.exists('./dalian/'):
                os.makedirs('./dalian/')
            xuhao = 0
            with open(path, 'w', newline='', encoding='utf-8') as f:
                file = csv.writer(f)
                file.writerow(['序号', '景区ID', '景区名称', '评论', '日期', '得分'])
                for page in range(1, int(total_page) + 1):
                    data = {
                        "arg": {
                            "channelType": 2,
                            "collapseType": 0,
                            "commentTagId": tagId[0],
                            "pageIndex": page,
                            "pageSize": 10,
                            "poiId": id[0],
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
                    try:
                        html = requests.post(postUrl, data=json.dumps(data)).text
                        html = json.loads(html)
                        for j in range(len(html['result']['items'])):
                            result0 = html['result']['items'][j]['content']
                            result1 = html['result']['items'][j]['publishTypeTag']
                            result2 = html['result']['items'][j]['score']
                            file.writerow([xuhao, id[0], id[1], result0, result1, result2])
                            print([xuhao, id[0], id[1] + tagId[1], result0, result1, result2])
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
        print(id[1], "爬取完成")