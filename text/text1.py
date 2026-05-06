import requests

url = "https://edith.xiaohongshu.com/api/sns/web/v2/comment/page?note_id=69d48dee000000001a022d3e&cursor=&top_comment_id=&image_formats=jpg,webp,avif&xsec_token=ABtT2ynFb0te0Yr3_wlufOM4yaD_LdUK2I20I0x9xaJBU%3D"

payload = {}
headers = {
  'accept': 'application/json, text/plain, */*',
  'accept-language': 'zh-CN,zh;q=0.9',
  'origin': 'https://www.xiaohongshu.com',
  'priority': 'u=1, i',
  'referer': 'https://www.xiaohongshu.com/',
  'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
  'sec-ch-ua-mobile': '?0',
  'sec-ch-ua-platform': '"macOS"',
  'sec-fetch-dest': 'empty',
  'sec-fetch-mode': 'cors',
  'sec-fetch-site': 'same-site',
  'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
  'x-b3-traceid': '6d6c0f5731e7ef92',
  'x-s': 'XYS_2UQhPsHCH0c1PUhMHjIj2erjwjQhyoPTqBPT49pjHjIj2eHjwjQ+GnPW/MPjNsQhPUHCHfM1qAZlPebKpASz8/z+nf8rzfEMGjTQ80pLPDpktMq9nbWhP9z+/B4SzSiFNFGAJbSzzBSs4FSsyMztJ/8L8pYxJ7mf8MmsN7po+0zka7myJrRSzDkDGF+xGDDU+gmFzDpxnnF68BTLnDTI+98Vnoq7y7pL2Lk82rMMyfk7zopyP9+P+dDhP74bnBIEpsTdapY+njV7/DR12b4s+gS8/LYNz9lEqo4ewLz0NUR8LbcEnfYS+n+dLAbG4BQk8S+Y4FQYGfD6LLL9Jnl+2nGjNsQh+sHCHjQR',
  'x-s-common': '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',
  'x-t': '1776676610008',
  'x-xray-traceid': 'ced516cfd40a4b0d93295e98736ed9ed',
  'Cookie': 'abRequestId=15dc0813-b2f2-5cba-8141-b705021355af; ets=1774856348639; xsecappid=xhs-pc-web; a1=19d3daea403o56sqjy5agrfcfwnfv81utcrfjw3rp30000377664; webId=63b6d0f89a515fafd0c9247037f86c6f; gid=yjfqf0dDq29Syjfqf0d04SEq8ql2KMAVv20kFFUFiSiEIiq8ihYy7V888qWWKK48SJqDjY0Y; web_session=040069b33c0945123a46c208ea3b4b5c420262; id_token=VjEAAF+nnrHJ88bQ756vkD77zK2upfEES5jRsStIW3dXl1Kvc4NMFFPLNipc66yTZ952+J0+fyYaXbqy226qyogBXQcNZP1bKzPDVWRnqrpEjb3OzxbqCOPER0UXAk2KG0lHofNJ; webBuild=6.7.0; unread={%22ub%22:%2269ccf8d2000000001a0276dc%22%2C%22ue%22:%2269de338c000000001d01c81f%22%2C%22uc%22:25}; acw_tc=0a8f044d17766759623187632e4ae8cbb669a913f988f07fef627fc2e28064; websectiga=59d3ef1e60c4aa37a7df3c23467bd46d7f1da0b1918cf335ee7f2e9e52ac04cf; sec_poison_id=72d11dde-9903-4572-8f0d-617e4b698555; loadts=1776676609002'
}

response = requests.request("GET", url, headers=headers, data=payload)

print(response.text)
