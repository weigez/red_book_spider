import requests


headers = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9",
    "origin": "https://www.xiaohongshu.com",
    "priority": "u=1, i",
    "referer": "https://www.xiaohongshu.com/",
    "sec-ch-ua": "\"Chromium\";v=\"146\", \"Not-A.Brand\";v=\"24\", \"Google Chrome\";v=\"146\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"macOS\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-site",
    "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36",
    "x-b3-traceid": "1accb43a20410642",
    "x-s": "XYS_2UQhPsHCH0c1PUhMHjIj2erjwjQhyoPTqBPT49pjHjIj2eHjwjQ+GnPW/MPjNsQhPUHCHfM1qAZlPebKpASz8/zD80zLPsT+aLTCJg8M+BFl/MYFLfq6aDlcJ9SzaFRCaSch2pZML9Thz/QOtMHAysTg+fz84DRE4Fk+/bbQJL+b+L43nfQ7JfWAP9Eh87mF/gYeqBbYN9EN8fpByBYFyUTI2bkxLDk1ybQeqomcnLQtJ/bTGF4PwLhUa/S+z9YNznD3/rp+zLQE8n4Parq3Pb4D+gzO8BqEPFSO2/H7y7SkyoSjLeqUP0QwJDMBc74+8D8tzoqFnsVh4bS7+MkE/LcjNsQh+sHCHjQR",
    "x-s-common": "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",
    "x-t": "1776238932753",
    "x-xray-traceid": "cec80b9970f46e600e09dbb17ae08ece"
}
cookies = {
    "abRequestId": "15dc0813-b2f2-5cba-8141-b705021355af",
    "ets": "1774856348639",
    "xsecappid": "xhs-pc-web",
    "a1": "19d3daea403o56sqjy5agrfcfwnfv81utcrfjw3rp30000377664",
    "webId": "63b6d0f89a515fafd0c9247037f86c6f",
    "gid": "yjfqf0dDq29Syjfqf0d04SEq8ql2KMAVv20kFFUFiSiEIiq8ihYy7V888qWWKK48SJqDjY0Y",
    "webBuild": "6.6.0",
    "acw_tc": "0ad582a217762386076914634e3b0dbb0fe04b06e82e2abdf6b846691b1540",
    "web_session": "040069b33c0945123a46c208ea3b4b5c420262",
    "id_token": "VjEAAF+nnrHJ88bQ756vkD77zK2upfEES5jRsStIW3dXl1Kvc4NMFFPLNipc66yTZ952+J0+fyYaXbqy226qyogBXQcNZP1bKzPDVWRnqrpEjb3OzxbqCOPER0UXAk2KG0lHofNJ",
    "unread": "{%22ub%22:%2269c77734000000001f005952%22%2C%22ue%22:%2269c73a860000000023011694%22%2C%22uc%22:18}",
    "websectiga": "7750c37de43b7be9de8ed9ff8ea0e576519e8cd2157322eb972ecb429a7735d4",
    "sec_poison_id": "7e633fff-3cde-44ea-ad34-3bc53f85803c",
    "loadts": "1776238932467"
}
url = "https://edith.xiaohongshu.com/api/sns/web/v2/comment/page"
params = {
    "note_id": "69d7c48f000000001b001072",
    "cursor": "",
    "top_comment_id": "",
    "image_formats": "jpg,webp,avif",
    "xsec_token": "ABcHxxwLZ9mVfgivpqPJglmZWV1V1MVh2lkj2LRnimyHM="
}
response = requests.get(url, headers=headers, cookies=cookies, params=params)

print(response.text)
print(response)