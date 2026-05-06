import execjs
import json
import time
import requests

# 读取 JS 文件内容
with open("get_x-s.js", "r", encoding="utf-8") as f:
    js_code = f.read()

# 编译 JS 上下文
ctx = execjs.compile(js_code)

# 构造请求体
json_data = {
    "cursor_score": "",
    "num": 31,
    "refresh_type": 1,
    "note_index": 28,
    "unread_begin_note_id": "",
    "unread_end_note_id": "",
    "unread_note_count": 0,
    "category": "homefeed.food_v3",
    "search_key": "",
    "need_num": 6,
    "image_formats": ["jpg", "webp", "avif"],
    "need_filter_image": False,
}

json_str = json.dumps(json_data, separators=(',', ':'), ensure_ascii=False)

# 调用 JS 函数获取 x-s
try:
    x_s = ctx.call("get_x_s", json_str)
    print("✅ x-s:", x_s)
    print(len(x_s))
except Exception as e:
    print("❌ JS 执行出错:", e)
    exit(1)

headers = {
  'accept': 'application/json, text/plain, */*',
  'accept-language': 'zh-CN,zh;q=0.9',
  'content-type': 'application/json;charset=UTF-8',
  'origin': 'https://www.xiaohongshu.com',
  'priority': 'u=1, i',
  'referer': 'https://www.xiaohongshu.com/',
  'sec-ch-ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
  'sec-ch-ua-mobile': '?0',
  'sec-ch-ua-platform': '"Windows"',
  'sec-fetch-dest': 'empty',
  'sec-fetch-mode': 'cors',
  'sec-fetch-site': 'same-site',
  'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
  'x-b3-traceid': 'c75d7229b499b034',
  'x-s': 'XYS_2UQhPsHCH0c1PUhlHjIj2erjwjQhyoPTqBPT49pjHjIj2eHjwjQgynEDJ74AHjIj2ePjwjQTJdPIP0Zlg9WUG0qM/SmOqnQzqLYIp04myeqEzfH7z0+DJjTecfSd4f8eqo+34BMDpDzcqFExLSzS87k8PFhI4pSl8/LFGMQo2dmE/Apma78wGnY9498FaBbkyrYGPrb0yAbpqo4+4LlA+74c+S812LGhGfbc+LI74jVl8fRwqpcEaAzwJFrIPLkpJLq3N9MaJjRT408YPr+8+AmP4d4i/DMeyoQnLrz/8rPFysR34049JMLF4/+fydY7GFlryAPMPFYFGgQc8aHVHdWFH0ijJ9Qx8n+FHdF=',
  'x-s-common': '2UQAPsHC+aIjqArjwjHjNsQhPsHCH0rjNsQhPaHCH0c1PUhlHjIj2eHjwjQgynEDJ74AHjIj2ePjwjQhyoPTqBPT49pjHjIj2ecjwjHMN0W1PsHVHdWMH0ijP/D78BbfwBHEPA8fPdZ74oQDqdSVGfYiPgpU+gp18fiEy9Gh4ezdynFMPeZIPePE+0DU+aHVHdW9H0ijHjIj2eqjwjHjNsQhwsHCHDDAwoQH8B4AyfRI8FS98g+Dpd4daLP3JFSb/BMsn0pSPM87nrldzSzQ2bPAGdb7zgQB8nph8emSy9E0cgk+zSS1qgzianYt8p+f/LzN4gzaa/+NqMS6qS4HLozoqfQnPbZEp98QyaRSp9P98pSl4oSzcgmca/P78nTTL08z/sVManD9q9z18np/8db8aob7JeQl4epsPrzsagW3Lr4ryaRApdz3agYDq7YM47HFqgzkanYMGLSbP9LA/bGIa/+nprSe+9LI4gzVPDbrJg+P4fprLFTALMm7+LSb4d+kpdzt/7b7wrQM498cqBzSpr8g/FSh+bzQygL9nSm7qSmM4epQ4flY/BQdqA+l4oYQ2BpAPp87arS34nMQyFSE8nkdqMD6pMzd8/4SL7bF8aRr+7+rG7mkqBpD8pSUzozQcA8Szb87PDSb/d+/qgzVJfl/4LExpdzQ4fRSy7bFP9+y+7+nJAzdaLp/2LSiz/zzcdbMagYiJdbCwB4QyFSfJ7b7yFSenS4o+A+A8BlO8p8c4A+Q4DbSPB8d8nzfz/QQy/pAPFSyz0QM4rbQyLTAynz98nTy/fpLLocFJDbO8p4c4FpQ4SPhG/Z98n8M4FpPJjRA8Sm78LDAzgQQ2rLM/op749bl4UTU8nTinDbw8/b+/fLILoqEaL+wqM8PJ9p/GDSBanT6qM+U+7+nJD8kanTdqM8n4rMQygpDqgb7t7zl4b4QPAmSPMm7aLSiJ9LA4gclanSOq9kM4e+74gz1qMm7nrSeG9lQPFSUP04VyAQQ+nLl4gzeaLp/NFSbadPILoz1qbSQcLuIafp88DclaLpULrRc4rT6qgqAa/+O8gYl4b4z/epSygiMqM8UprlQz/mA+fpDq9Sc4ok0Lo4UaL+t8n8n498Qy94A+0mgqDSea9pDJURSpM8FPFDA+9pnqg4fwrQ8qDSiLgpQ2epS2bi9q9DIPoP9a/8SLMm7GLSbwo4Q4DGAqb87nDShG7pQynpSPnMjpoSs89p84gq9aLplqfMn4BYELFES8Dbw8pSl4rRS4g4IaL+C+LSiy9zPpdz0z7pFqrSe4fpfG0mSpSm7NFkM4B8Q4DM1tMmFnrDAarSFJBSTanV6qMS+ad+gqd8SyM87zFYc4oQQPFYCa/P7qMzc4bpQcA4S8rz3+DSeGfSOPbQ7anYztFSbcnprLozbcdpF8rYc4FMQ2bqIaLptq7YSPBpLpd4GGFlM+LS94gcULoc3JgpFwrS3zSQQ2bchanSjzrSi8Bp3G0pAy0S3qfQM4M+QzgrFaS87yjTM47QQ4fzS8DzkNFDAzf8oqA+Sngp72oQn4BEYaL8i8FQB8DSiwepUqgzcanSUOaHVHdWEH0iU+0PU+/G7+eHVHdWlPsHCPsIj2erlH0ijJfRUJnbVHjIj2erUH0ijP/q9w/DU+eHFw/PEP/Vl+AGEPeqAw/WIP/DEHdF=',
  'x-t': '1769924270755',
  'x-xray-traceid': 'ce0bda8d453efd14e7ddd092d5f08d87',
  'xy-direction': '18',
  'Cookie': 'abRequestId=15dc0813-b2f2-5cba-8141-b705021355af; ets=1774856348639; webBuild=6.2.2; xsecappid=xhs-pc-web; a1=19d3daea403o56sqjy5agrfcfwnfv81utcrfjw3rp30000377664; webId=63b6d0f89a515fafd0c9247037f86c6f; gid=yjfqf0dDq29Syjfqf0d04SEq8ql2KMAVv20kFFUFiSiEIiq8ihYy7V888qWWKK48SJqDjY0Y; web_session=040069b33c0945123a461061ff3b4b16b557c0; id_token=VjEAAJLagJ2+gSyedY8izPLkV/KxG9qVPg3ktjBhWYoRlDTeesuPYtkNKium7yKaEcS5DqG7Irdv97NSY0nzX7ZzQG8nOGrFVH+bpX2huoNBA8AGp8CzrT5KwfEzFsggm6OGfCCM; acw_tc=0a5087f717748579961985360e616054ebe237e34058328a50f4f884734aa8; unread={%22ub%22:%2269ac0424000000002202cc3d%22%2C%22ue%22:%2269aab4ba000000002303b581%22%2C%22uc%22:65}; websectiga=cffd9dcea65962b05ab048ac76962acee933d26157113bb213105a116241fa6c; sec_poison_id=d8faa5be-1a69-41ab-b2f3-21376be80fb5; loadts=1774859302540'
}


response = requests.get(
    'https://edith.xiaohongshu.com/api/sns/web/v2/comment/sub/page?note_id=69d7c48f000000001b001072&root_comment_id=69db469d000000003501d0f8&num=10&cursor=69dfc3410000000035016cdf&image_formats=jpg,webp,avif&top_comment_id=&xsec_token=ABcHxxwLZ9mVfgivpqPJglmZWV1V1MVh2lkj2LRnimyHM%3D',
    headers=headers,
    data=json_str
)

print("\n📡 状态码:", response.status_code)
print("📄 响应内容:")
print(response.text)
