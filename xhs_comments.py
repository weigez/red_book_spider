# -*- coding: utf-8 -*-
"""
从浏览器打开的「笔记链接」抓取该笔记下的全部评论，并保存为 CSV。

翻页说明：第一次请求 cursor 为空；之后每一页的 cursor 必须由上一页响应里的
data.cursor 原样带入，不能自己编造或推算。你看到的 69cb68e8... 等字符串是服务端
生成的分页锚点（通常与当页最后一条评论相关），规律就是「用接口返回值」。
"""
from __future__ import annotations

import csv
import os
from pathlib import Path
import random
import re
import sys
import time
from datetime import datetime
from typing import Any
from urllib.parse import parse_qs, unquote, urlparse

import requests

# 加载同目录 .env 文件（若存在），避免提交敏感凭证到 git
def _load_dotenv() -> None:
    env_path = Path(__file__).resolve().parent / ".env"
    if not env_path.is_file():
        return
    with open(env_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, val = line.partition("=")
            key, val = key.strip(), val.strip()
            if key and key not in os.environ:
                os.environ[key] = val

_load_dotenv()

# Cookie / x-s-common 从环境变量读取，未设置时使用内置默认值（默认值可能已过期）
# 推荐：复制 .env.example 为 .env 并填入浏览器开发者工具中获取的有效值
_XS_COMMON = os.environ.get(
    "XHS_X_S_COMMON",
    "2UQAPsHCPUIjqArjwjHjNsQhPsHCH0rjNsQhPaHCH0c1PUhAHjIj2eHjwjQ+GnPW/MPjNsQhPUHCHdYiqUMIGUM78nHjNsQh+sHCH0G1PjhAHjIj2eLjwjHlwncA8BbSG/cIP9uM+d+lydDMGn4U8f+f49Ef40Wl4gz0qf8x4A+UqePIPeZIPAq7+0GFHjIj2eGjwjHjNsQh+UHCHjHVHdWhH0ija/PhqDYD87+xJ7mdag8Sq9zn494QcUT6aLpPJLQy+nLApd4G/B4BprShLA+jqg4bqD8S8gYDPBp3Jf+m2DMBnnEl4BYQyrkSzB8+zrTM4bQQPFTAnnRUpFYc4r4UGSGILeSg8DSkN9pgGA8SngbF2pbmqbmQPA4Sy9Ma+SbPtApQy/8A8BES8p+fqpSHqg4VPdbF+LHIzrQQ2sTczFzkN7+n4BTQ2BzA2op7q0zl4BSQyopYaLLA8/+Pp0mQPM8LaLP78/mM4BIUcLzTqFl98Lz/a7+/LoqMaLp9q9Sn4rkOqgqhcdp78SmI8BpLzS4OagWFprSk4/8yLo4ULopF+LS9JBbPGf4AP7bF2rSh8gPlpd4HanTMJLS3agSSyf4AnaRgpB4S+9p/qgzSNFc7qFz0qBSI8nzSngQr4rSe+fprpdqUaLpwqM+l4Bl1Jb+M/fkn4rS9J9p3qgcAGMi7qM86+B4Qzp+EanYbqLWEqgpQ2BY1qgih8FS3an86qg43aL+ypF46P7+DJrRSpSm7PFS9cnLI8f4S8emk/DSk+gPAanQfPdpFcLSka7+k8o8SyMkw8pzc4ez1cLRSpMm7zLS9nLlYPe4S8dp7cn4fN7+fqg4ca/+/qDShz/pP4g47Ggb7t7QSy9YycLESPLMw8/mc4ASQcFEApDl68p+jaL8Qy9RAL7H7qM81zfSQy94ApS8F/LSk4nzlqgq34obFpFDAPBLALo4QanY68/+M4ebQyLRAydpFP74M4BEALo4GaL+0JrDAagHU+9l3PDDM8/bM4r+QzpP6aLptqAmc4BEInLSm/Amt8pSfzebQzgQc/MmFa9Rl4A+QPFRS2obFpMbP+npk20+ApdmT/FSi8g+n8BzAy7bFLrlM474Q4jRSLMm74DSka9pncLSPaL+D8pSA4fp/qgcEa/P7qM8M47LFc0YlanTg2LS987+hzDRSy9498Lz/+fpDpdzwanTBPLDAL/8t4g4DanTi2rShJ9pnnjTlqb+O8/mM4FYQygp+Ggb7NFQf89prPB4AzopFp/Ql49+QcFIUaLpl/DQn4rlTpd4sagY9qMSUPBLAa/FRHjIj2eDjwjFlP/ZU+0rhP0cVHdWlPsHCPsIj2erlH0ijJfRUJnbVHjIj2erUH0ijP/q7+eDF+eDIP0r9+eVl+AqF+eH7P0PlweGMHdF=",
)
_COOKIE = os.environ.get(
    "XHS_COOKIE",
    "abRequestId=15dc0813-b2f2-5cba-8141-b705021355af; ets=1774856348639; xsecappid=xhs-pc-web; a1=19d3daea403o56sqjy5agrfcfwnfv81utcrfjw3rp30000377664; webId=63b6d0f89a515fafd0c9247037f86c6f; gid=yjfqf0dDq29Syjfqf0d04SEq8ql2KMAVv20kFFUFiSiEIiq8ihYy7V888qWWKK48SJqDjY0Y; web_session=040069b33c0945123a46c208ea3b4b5c420262; id_token=VjEAAF+nnrHJ88bQ756vkD77zK2upfEES5jRsStIW3dXl1Kvc4NMFFPLNipc66yTZ952+J0+fyYaXbqy226qyogBXQcNZP1bKzPDVWRnqrpEjb3OzxbqCOPER0UXAk2KG0lHofNJ; unread={%22ub%22:%2269e80bff000000002200134f%22%2C%22ue%22:%2269e4f749000000002200f91e%22%2C%22uc%22:24}; webBuild=6.7.0; websectiga=2a3d3ea002e7d92b5c9743590ebd24010cf3710ff3af8029153751e41a6af4a3; sec_poison_id=ab8d4dd9-de5a-40e7-984d-980bf4efce36; acw_tc=0ad5849c17769230284257001eebaadc4c4cc1fe53acbe5e0e66b30b91d04f; loadts=1776923044524",
)

HEADERS = {
    "accept": "application/json, text/plain, */*",
    "referer": "https://www.xiaohongshu.com/",
    "user-agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36"
    ),
    "x-s-common": _XS_COMMON,
    "Cookie": _COOKIE,
}

API_URL = "https://edith.xiaohongshu.com/api/sns/web/v2/comment/page"
PAGE_SLEEP_MIN = 1.5
PAGE_SLEEP_MAX = 3.0

_NOTE_ID_RE = re.compile(r"/(?:explore|discovery/item)/([0-9a-f]{24})", re.I)


def parse_xhs_note_url(url: str) -> tuple[str, str]:
    """从笔记页 URL 解析 note_id 与 xsec_token（若有）。"""
    u = url.strip()
    parsed = urlparse(u)
    qs = parse_qs(parsed.query)
    xsec = ""
    if "xsec_token" in qs:
        xsec = unquote(qs["xsec_token"][0])
    m = _NOTE_ID_RE.search(parsed.path)
    if m:
        return m.group(1), xsec
    # 少数短链或纯 path：尝试在整段 URL 文本里找 24 位 hex
    m2 = re.search(r"([0-9a-f]{24})", u, re.I)
    if m2:
        return m2.group(1).lower(), xsec
    raise ValueError(
        "无法从链接中解析笔记 ID，请粘贴 PC 网页笔记地址，"
        "例如 https://www.xiaohongshu.com/explore/xxxxxxxx？xsec_token=..."
    )


def _user_info(comment: dict[str, Any]) -> tuple[str, str]:
    u = comment.get("user_info") or comment.get("userInfo") or {}
    nick = u.get("nickname") or u.get("nick_name") or ""
    uid = str(u.get("user_id") or u.get("userId") or "")
    return nick, uid


def _flatten_comment(
    note_id: str, comment: dict[str, Any], parent_id: str = ""
) -> list[dict[str, Any]]:
    nick, uid = _user_info(comment)

    create_time_raw = comment.get("create_time") or comment.get("time") or ""
    create_time_formatted = ""
    if create_time_raw:
        try:
            timestamp = int(create_time_raw)
            if timestamp > 1e12:  # 毫秒级时间戳
                timestamp = timestamp / 1000
            create_time_formatted = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
        except (ValueError, TypeError):
            create_time_formatted = str(create_time_raw)

    row: dict[str, Any] = {
        "nickname": nick,
        "user_id": uid,
        "content": (comment.get("content") or "").replace("\r", " ").replace("\n", " "),
        "like_count": comment.get("like_count") or comment.get("likeCount") or 0,
        "create_time": create_time_formatted,
        "ip_location": comment.get("ip_location") or comment.get("ipLocation") or "",
    }
    return [row]


def fetch_all_comments(
    note_id: str, xsec_token: str, headers: dict[str, str]
) -> list[dict[str, Any]]:
    cursor = ""
    all_rows: list[dict[str, Any]] = []
    session = requests.Session()
    page = 0
    max_retries = 3
    temp_file = f"xhs_comments_{note_id}_temp.csv"

    while True:
        page += 1
        params = {
            "note_id": note_id,
            "cursor": cursor,
            "top_comment_id": "",
            "image_formats": "jpg,webp,avif",
            "xsec_token": xsec_token,
        }

        retry_count = 0
        while retry_count <= max_retries:
            try:
                resp = session.get(API_URL, headers=headers, params=params, timeout=30)
                resp.raise_for_status()
                j = resp.json()
                break
            except requests.exceptions.HTTPError as e:
                if e.response.status_code == 461:
                    retry_count += 1
                    if retry_count <= max_retries:
                        wait_time = random.uniform(5, 10) * retry_count
                        print(f"遇到 461 错误，第 {retry_count} 次重试，等待 {wait_time:.1f} 秒...")
                        time.sleep(wait_time)
                    else:
                        raise RuntimeError(
                            f"连续 {max_retries} 次遇到 461 错误，请检查 Cookie 和 x-s-common 是否过期，或稍后重试"
                        )
                else:
                    raise
            except (requests.exceptions.RequestException, requests.exceptions.Timeout) as e:
                retry_count += 1
                if retry_count <= max_retries:
                    wait_time = random.uniform(2, 5) * retry_count
                    print(f"请求失败，第 {retry_count} 次重试，等待 {wait_time:.1f} 秒... 错误: {e}")
                    time.sleep(wait_time)
                else:
                    raise

        if not j.get("success"):
            raise RuntimeError(f"接口返回失败: {j.get('msg') or j}")

        data = j.get("data") or {}
        comments = data.get("comments") or []

        for c in comments:
            if isinstance(c, dict):
                all_rows.extend(_flatten_comment(note_id, c))

        has_more = bool(data.get("has_more"))
        next_cursor = str(data.get("cursor") or "")

        print(
            f"第 {page} 页: 本页 {len(comments)} 条顶层评论, "
            f"累计行数 {len(all_rows)}, has_more={has_more}, 下一页 cursor 前缀={next_cursor[:16]}…"
        )

        if all_rows:
            save_csv(all_rows, temp_file)

        if not has_more:
            break
        if not next_cursor:
            print("警告: has_more 为真但未返回 cursor，停止翻页以防死循环。")
            break
        if next_cursor == cursor:
            print("警告: cursor 未变化，停止翻页。")
            break
        cursor = next_cursor
        sleep_time = random.uniform(PAGE_SLEEP_MIN, PAGE_SLEEP_MAX)
        time.sleep(sleep_time)

    return all_rows


def save_csv(rows: list[dict[str, Any]], path: str) -> None:
    if not rows:
        print("没有评论数据，未写入 CSV。")
        return
    fieldnames = list(rows[0].keys())
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"已保存 {len(rows)} 行到 {path}")


def main() -> None:
    if len(sys.argv) > 1:
        raw_url = sys.argv[1]
    else:
        raw_url = input("请粘贴小红书笔记链接（含浏览器地址栏里的 xsec_token 更佳）: ").strip()

    note_id, xsec = parse_xhs_note_url(raw_url)
    print(f"note_id={note_id}, xsec_token={'(空)' if not xsec else xsec[:20] + '…'}")

    temp_file = f"xhs_comments_{note_id}_temp.csv"

    try:
        rows = fetch_all_comments(note_id, xsec, HEADERS)
        out_name = f"xhs_comments_{note_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        save_csv(rows, out_name)

        if os.path.exists(temp_file):
            os.remove(temp_file)
            print(f"已清理临时文件: {temp_file}")

    except Exception as e:
        print(f"\n程序出错: {e}")
        if os.path.exists(temp_file):
            print(f"已保存的数据已备份到临时文件: {temp_file}")
            print(f"请检查临时文件内容并手动重命名为最终文件名")
        raise


if __name__ == "__main__":
    main()
