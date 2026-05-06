import requests
import json


headers = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9",
    "content-type": "application/json;charset=UTF-8",
    "origin": "https://www.xiaohongshu.com",
    "priority": "u=1, i",
    "referer": "https://www.xiaohongshu.com/",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"macOS\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-site",
    "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "x-b3-traceid": "b0be924eec08fef2",
    "x-rap-param": "ByQBBAAAAAEAAAAUAAAA9I8IMP4AACd0AAAAGQAAAAAAAAAAbDRhdsDbzl/fN26KmgAl/851jh0AAAAQLcgiu46COM8illiIvfBSBkvJlQwJ6LD8F3/EnuuAbMk6VmWULQ8MjQ03u2NuGbfZpqml5iUvOlisMDU4z05m8xJlyYu/CImjkqjjzjG2vtdyMNfTJeJermBEXd8hAQt67z/FXMk+YO/5d/t8SU6CbN+2lIA3QRBYFEkBQfQUiko4DDLu4LIvDrXKNUFxVDILqJymWHvYCwgKiVvmRmNc+WFfq49IouACIujdRKCnZR7xoug7BDSRYq/DRkYpp55gcdNPZigkg+J12ksHZDQlsOLhhxAwTOiPi6zHTE9AxBHgoT9Q3Gn4ZI6xXuYwRyUWAAAA4w==",
    "x-s": "XYS_2UQhPsHCH0c1PUhMHjIj2erjwjQhyoPTqBPT49pjHjIj2eHjwjQ+GnPW/MPjNsQhPUHCHfM1qAZAPebK8MQYa7bl4Lpz4brEzFG9pDpIPBSD4f4y8d+wGMHh+p8e+9khnL43a/QxPpP7a/zD2drMpLYwN9MfnDzz2gZFwgLhaoYj8rE6PnQ9prSs8ppS4nltJFSzp0q98pi6+/b/a7S6abzIJMiUNFECz04tzjTlzbLIaDYNnbP7nSGhtAqIprMeJdmALdkaaSmpGpcAJrzSaM+18b8yJB+kz/mtLDS3PrRH/SQaprMApebQJDRLnBIMPaRAcdmUwLTf+/D3HjIj2ecjwjQ6GfkSG7cjKc==",
    "x-s-common": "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",
    "x-t": "1776911964472",
    "x-xray-traceid": "cedc1a6c90f002ba4370a2e2be1566dc"
}
cookies = {
    "abRequestId": "15dc0813-b2f2-5cba-8141-b705021355af",
    "ets": "1774856348639",
    "xsecappid": "xhs-pc-web",
    "a1": "19d3daea403o56sqjy5agrfcfwnfv81utcrfjw3rp30000377664",
    "webId": "63b6d0f89a515fafd0c9247037f86c6f",
    "gid": "yjfqf0dDq29Syjfqf0d04SEq8ql2KMAVv20kFFUFiSiEIiq8ihYy7V888qWWKK48SJqDjY0Y",
    "web_session": "040069b33c0945123a46c208ea3b4b5c420262",
    "id_token": "VjEAAF+nnrHJ88bQ756vkD77zK2upfEES5jRsStIW3dXl1Kvc4NMFFPLNipc66yTZ952+J0+fyYaXbqy226qyogBXQcNZP1bKzPDVWRnqrpEjb3OzxbqCOPER0UXAk2KG0lHofNJ",
    "unread": "{%22ub%22:%2269e80bff000000002200134f%22%2C%22ue%22:%2269e4f749000000002200f91e%22%2C%22uc%22:24}",
    "acw_tc": "0ad5990117769111209652523e4daadfe68e64e479a8f260b7760ffe637807",
    "websectiga": "8886be45f388a1ee7bf611a69f3e174cae48f1ea02c0f8ec3256031b8be9c7ee",
    "sec_poison_id": "755ebb70-4eed-421d-9b15-1a7bd35abd37",
    "webBuild": "6.7.0",
    "loadts": "1776911766941"
}
url = "https://edith.xiaohongshu.com/api/sns/web/v1/search/notes"
data = {
    "keyword": "taptap和steam区别",
    "page": 2,
    "page_size": 20,
    "search_id": "2g9who9a03dkufgarrjol",
    "sort": "general",
    "note_type": 0,
    "ext_flags": [],
    "geo": "",
    "image_formats": [
        "jpg",
        "webp",
        "avif"
    ]
}
data = json.dumps(data, separators=(',', ':'))
response = requests.post(url, headers=headers, cookies=cookies, data=data)

print(response.text)
print(response)