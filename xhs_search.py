# -*- coding: utf-8 -*-
"""
小红书搜索：按关键词翻页，只采集笔记详情页链接（与标题、note_id），保存为 CSV。

需有效的 Cookie、x-s-common 等；过期后从浏览器开发者工具重新复制。
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
import time
import urllib.parse
from datetime import datetime
from pathlib import Path
from typing import Any

import requests

# ---------- 与浏览器一致的鉴权头（需定期更新）----------
headers = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9",
    "content-type": "application/json;charset=UTF-8",
    "origin": "https://www.xiaohongshu.com",
    "priority": "u=1, i",
    "referer": "https://www.xiaohongshu.com/",
    "sec-ch-ua": '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"macOS"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-site",
    "user-agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36"
    ),
    "x-b3-traceid": "63050532fc9e6a9f",
    "x-rap-param": "ByQBBAAAAAEAAAAUAAAAtB4+pOAAACd0AAAADwAAAAAAAAAAZ2tiYjJIoq6cKnJHfhR6ZvuV17wAAAAQKKwqBkiDGmEqd4qk2LMhmAHIwg1dIr1ynb8pZ50EIQzN7Rw3bzxsROeyidTNaCKhVol93XdCGUYjr/+3kSF0TeiwMx4ci5+z+OYhOGcmPTpYeomTPChVKk5MGlo43e3QtVmmT+I1Xmwjh25fVVsUKpyTZ1sLYp9e7CJ524kxsLAuwwOxgC50ZncJCEirk5jpoGQPS9K6FdhNfrq/UVDgEwvU9x2wC6x7DOSwMUgPQL8AAACm",
    "x-s": "XYS_2UQhPsHCH0c1PUhMHjIj2erjwjQhyoPTqBPT49pjHjIj2eHjwjQ+GnPW/MPjNsQhPUHCHfM1qAZlPebKpASz8/zPwr8BwBR08DzMafTFcFRa2fVF4SbVcDS7zrRY4nbiLf4g89bkynT9c08e8F8xPd4aJfMMnrWIwrMtPAW9PrkBwL+Pwnh6ynYE+AQGnBqU+nEQ2aT92nIhLSrFLfkHLnRE+F40+dYYJoYY2LRit9zsqrkVnn4PypzVprF9G9zM/pSx+pk+y0SQL/zYPMQw80py+LP9L9LMGpql+oYgaLl/wrlLnDl9JSbCydDEyMzjy7Wh2sRPwrT0cD4TGp+E+fPjNsQh+sHCHfRjyfp04sQR",
    "x-s-common": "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",
    "x-t": "1776911767858",
    "x-xray-traceid": "cedc18ec82f002ae9142d3b213b38a98",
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
    "loadts": "1776911766941",
}

SEARCH_URL = "https://edith.xiaohongshu.com/api/sns/web/v1/search/notes"
DEFAULT_PAGES = 1
PAGE_SIZE = 20
SEARCH_INTERVAL_MIN = 0.5
SEARCH_INTERVAL_MAX = 1.2

CSV_FIELDS = (
    "search_keyword",
    "note_id",
    "title",
    "detail_url",
)


def parse_search_url(url: str) -> dict[str, Any]:
    """从搜索结果页 URL 提取 keyword、note_type、sort 等参数。"""
    if not url.startswith("http"):
        url = "https://" + url.lstrip("/")
    parsed = urllib.parse.urlparse(url)
    qs = urllib.parse.parse_qs(parsed.query, keep_blank_values=True)

    keyword = qs.get("keyword", [""])[0]
    # 小红书搜索结果页的 keyword 可能被多次 URL-encode，循环解码至稳定
    while True:
        decoded = urllib.parse.unquote(keyword)
        if decoded == keyword:
            break
        keyword = decoded

    note_type = int(qs.get("type", [0])[0]) if qs.get("type") else 0
    sort = qs.get("sort", ["general"])[0]

    return {"keyword": keyword, "note_type": note_type, "sort": sort}


def _base36encode(
    number: int, alphabet: str = "0123456789abcdefghijklmnopqrstuvwxyz"
) -> str:
    if not isinstance(number, int):
        raise TypeError("number must be an integer")
    if number < 0:
        return "-" + _base36encode(-number, alphabet)
    if 0 <= number < len(alphabet):
        return alphabet[number]
    base36 = ""
    n = number
    while n:
        n, i = divmod(n, len(alphabet))
        base36 = alphabet[i] + base36
    return base36 or "0"


def _new_search_id() -> str:
    e = int(time.time() * 1000) << 64
    t = int(random.uniform(0, 2147483646))
    return _base36encode((e + t), "0123456789abcdefghijklmnopqrstuvwxyz")


def _parse_note_from_search_item(item: dict[str, Any]) -> dict[str, str] | None:
    if not isinstance(item, dict):
        return None
    model = (item.get("model_type") or item.get("modelType") or "").lower()
    if model in ("hot_query", "recommend_query", "rec_query", "recommendquery"):
        return None
    if model and model != "note":
        if not (item.get("note_card") or item.get("noteCard") or item.get("note")):
            return None

    nested = item.get("note")
    if isinstance(nested, dict):
        note_id = nested.get("id") or nested.get("note_id")
        xsec = nested.get("xsec_token") or nested.get("xsecToken") or ""
        title = (
            nested.get("display_title")
            or nested.get("title")
            or ""
        )
    else:
        note_id = item.get("id") or item.get("note_id") or item.get("noteId")
        xsec = item.get("xsec_token") or item.get("xsecToken") or ""
        title = item.get("title") or item.get("display_title") or ""
        card = item.get("note_card") or item.get("noteCard") or {}
        if isinstance(card, dict) and (not (title and str(title).strip())):
            title = card.get("display_title") or card.get("title") or ""

    if not note_id or not isinstance(note_id, str):
        return None
    if not re.match(r"^[0-9a-f]{24}$", note_id, re.I):
        return None
    note_id = note_id.lower()
    if isinstance(xsec, str):
        xsec = xsec.strip()
    else:
        xsec = str(xsec) if xsec else ""
    if isinstance(title, str):
        title = title.strip()
    else:
        title = str(title) if title else ""

    q = urllib.parse.urlencode({"xsec_token": xsec}) if xsec else ""
    detail_url = f"https://www.xiaohongshu.com/explore/{note_id}"
    if q:
        detail_url = f"{detail_url}?{q}"
    return {
        "note_id": note_id,
        "xsec_token": xsec,
        "title": title,
        "detail_url": detail_url,
    }


def search_notes_paginated(
    session: requests.Session,
    keyword: str,
    max_pages: int,
    *,
    note_type: int = 0,
    sort: str = "general",
) -> tuple[list[dict[str, str]], str]:
    search_id = _new_search_id()
    seen: set[str] = set()
    out: list[dict[str, str]] = []
    for page in range(1, max_pages + 1):
        payload: dict[str, Any] = {
            "keyword": keyword,
            "page": page,
            "page_size": PAGE_SIZE,
            "search_id": search_id,
            "sort": sort,
            "note_type": note_type,
            "ext_flags": [],
            "geo": "",
            "image_formats": ["jpg", "webp", "avif"],
        }
        body = json.dumps(payload, separators=(",", ":"))
        r = session.post(SEARCH_URL, data=body, timeout=30)
        if r.status_code != 200:
            raise RuntimeError(
                f"搜索第 {page} 页 HTTP {r.status_code}: {r.text[:500]}"
            )
        j = r.json()
        if not j.get("success"):
            raise RuntimeError(f"搜索第 {page} 页失败: {j.get('msg') or j}")
        data = j.get("data")
        if not data:
            raise RuntimeError(
                f"搜索第 {page} 页 data 为空；服务端提示: {j.get('msg', '')!r}。"
                f" 请换 Cookie 或重试。原始响应: {r.text[:800]}"
            )
        if data.get("search_id"):
            search_id = str(data["search_id"])
        items = data.get("items") or data.get("notes") or []
        for it in items:
            if not isinstance(it, dict):
                continue
            meta = _parse_note_from_search_item(it)
            if not meta:
                continue
            nid = meta["note_id"]
            if nid in seen:
                continue
            seen.add(nid)
            out.append(meta)
        if page < max_pages:
            time.sleep(random.uniform(SEARCH_INTERVAL_MIN, SEARCH_INTERVAL_MAX))
    return out, search_id


def save_csv(rows: list[dict[str, str]], path: Path) -> None:
    if not rows:
        print("没有链接数据，未写入 CSV。")
        return
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(CSV_FIELDS), extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"已保存 {len(rows)} 行到 {path}")


import sys


def _interactive_input() -> tuple[str, int, int, str]:
    """交互式采集：提示用户输入 URL 或关键词、翻页数。"""
    print("=" * 60)
    print("  小红书搜索 · 交互模式")
    print("=" * 60)
    print()
    print("请粘贴搜索结果页 URL，或直接输入关键词：")
    print("  (例如: https://www.xiaohongshu.com/search_result/?keyword=...)")
    print()
    url = input("URL / 关键词: ").strip()

    if url.startswith("http"):
        p = parse_search_url(url)
        keyword = p["keyword"]
        note_type = p["note_type"]
        sort = p["sort"]
        print(f"  → 解析: 关键词={keyword}, note_type={note_type}, sort={sort}")
    else:
        keyword = url
        note_type = 0
        sort = "general"

    if not keyword:
        print("未检测到关键词，退出。")
        sys.exit(0)

    pages_str = input(f"翻页数 (默认 {DEFAULT_PAGES}): ").strip()
    if not pages_str:
        pages = DEFAULT_PAGES
    else:
        try:
            pages = int(pages_str)
        except ValueError:
            print(f"输入无效，使用默认值 {DEFAULT_PAGES}")
            pages = DEFAULT_PAGES
    if pages < 1:
        print("翻页数必须 >= 1，退出。")
        sys.exit(1)

    return keyword, pages, note_type, sort


def main() -> None:
    # 没有传任何命令行参数时进入交互模式
    if len(sys.argv) == 1:
        keyword, pages, note_type, sort = _interactive_input()
        output = ""
    else:
        parser = argparse.ArgumentParser(
            description="小红书搜索，按页数采集笔记详情页链接并保存为 CSV。"
        )
        parser.add_argument(
            "--keyword",
            "-k",
            default="",
            help="搜索关键词",
        )
        parser.add_argument(
            "--url",
            "-u",
            default="",
            help="小红书搜索结果页完整 URL（会从中解析 keyword、note_type、sort 等参数）",
        )
        parser.add_argument(
            "--pages",
            "-n",
            type=int,
            default=DEFAULT_PAGES,
            metavar="N",
            help=f"要翻的搜索页数（每页 about {PAGE_SIZE} 条），默认 {DEFAULT_PAGES}",
        )
        parser.add_argument(
            "-o",
            "--output",
            default="",
            help="输出 CSV 路径；默认写到脚本同目录、带时间戳的文件名",
        )
        args = parser.parse_args()
        if args.pages < 1:
            parser.error("--pages 须为 >= 1 的整数")

        pages = args.pages
        output = args.output

        if args.url:
            parsed = parse_search_url(args.url)
            keyword = parsed["keyword"]
            note_type = parsed["note_type"]
            sort = parsed["sort"]
            print(f"从 URL 解析 → 关键词: {keyword}, note_type: {note_type}, sort: {sort}")
        elif args.keyword:
            keyword = args.keyword
            note_type = 0
            sort = "general"
        else:
            parser.error("请提供 --keyword / -k 或 --url / -u 参数")

    out_dir = Path(__file__).resolve().parent / "detail_links"
    out_dir.mkdir(parents=True, exist_ok=True)
    if output:
        p = Path(output)
        out_csv = p if p.is_absolute() else (out_dir / p)
    else:
        out_csv = out_dir / (
            f"xhs_search_links_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )

    session = requests.Session()
    session.headers.update({k: v for k, v in headers.items()})
    session.cookies.update(cookies)

    print(f"关键词: {keyword}，翻页数: {pages}")
    notes, _ = search_notes_paginated(
        session, keyword, pages, note_type=note_type, sort=sort
    )
    print(f"共 {len(notes)} 条详情链接（去重后）。")

    rows: list[dict[str, str]] = []
    for m in notes:
        rows.append(
            {
                "search_keyword": keyword,
                "note_id": m["note_id"],
                "title": m["title"],
                "detail_url": m["detail_url"],
            }
        )
    save_csv(rows, out_csv)
    if rows:
        print(f"完成: {out_csv}")


if __name__ == "__main__":
    main()
