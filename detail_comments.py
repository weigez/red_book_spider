# -*- coding: utf-8 -*-
"""
从同级目录「详情页链接.csv」的 detail_url 列读取笔记链接，批量拉取各笔记下评论，合并保存为一个 CSV。

鉴权与 xhs_comments.py 一致，Cookie / x-s-common 过期后需从浏览器开发者工具更新 xhs_comments 中的 HEADERS。
"""
from __future__ import annotations

import argparse
import csv
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any

from xhs_comments import HEADERS, fetch_all_comments, parse_xhs_note_url

DEFAULT_INPUT = "detail_links/xhs_search_links_20260506_140017.csv"

OUT_FIELDS = (
    "search_keyword",
    "note_id",
    "title",
    "detail_url",
    "nickname",
    "user_id",
    "content",
    "like_count",
    "create_time",
    "ip_location",
)


def _read_urls(csv_path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        if not r.fieldnames or "detail_url" not in r.fieldnames:
            raise SystemExit("CSV 须包含表头，且含 detail_url 列。")
        for i, row in enumerate(r, start=1):
            url = (row.get("detail_url") or "").strip()
            if not url:
                print(f"第 {i} 行: 跳过，detail_url 为空")
                continue
            rows.append(
                {
                    "detail_url": url,
                    "search_keyword": (row.get("search_keyword") or "").strip(),
                    "note_id_csv": (row.get("note_id") or "").strip(),
                    "title": (row.get("title") or "").strip(),
                }
            )
    return rows


def _enrich_rows(
    comment_rows: list[dict[str, Any]],
    *,
    search_keyword: str,
    note_id: str,
    title: str,
    detail_url: str,
) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for r in comment_rows:
        m: dict[str, Any] = {
            "search_keyword": search_keyword,
            "note_id": note_id,
            "title": title,
            "detail_url": detail_url,
            "nickname": r.get("nickname", ""),
            "user_id": r.get("user_id", ""),
            "content": r.get("content", ""),
            "like_count": r.get("like_count", 0),
            "create_time": r.get("create_time", ""),
            "ip_location": r.get("ip_location", ""),
        }
        out.append(m)
    return out


def _save_merged(
    all_rows: list[dict[str, Any]],
    path: Path,
) -> None:
    if not all_rows:
        print("没有评论数据，未写入 CSV。")
        return
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(OUT_FIELDS), extrasaction="ignore")
        w.writeheader()
        w.writerows(all_rows)
    print(f"已保存 {len(all_rows)} 行到 {path}")


def main() -> None:
    base = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="从详情页链接 CSV 批量采集评论。")
    parser.add_argument(
        "-i",
        "--input",
        default=str(base / DEFAULT_INPUT),
        help=f"输入 CSV 路径，默认 脚本目录/{DEFAULT_INPUT}",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="",
        help="输出合并 CSV 路径；默认 脚本目录下带时间戳的文件名",
    )
    parser.add_argument(
        "--start",
        type=int,
        default=1,
        metavar="N",
        help="从第 N 条链接开始（1 起算，用于断点续跑）",
    )
    args = parser.parse_args()

    in_path = Path(args.input)
    if not in_path.is_file():
        raise SystemExit(f"找不到输入文件: {in_path}")

    if args.start < 1:
        parser.error("--start 须为 >= 1 的整数")

    todo = _read_urls(in_path)
    if not todo:
        print("没有可处理的 detail_url，退出。")
        sys.exit(0)

    out_path = (
        Path(args.output)
        if args.output
        else (base / f"xhs_detail_comments_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
    )
    if not out_path.is_absolute():
        out_path = base / out_path

    total = len(todo)
    start_idx = max(0, args.start - 1)
    merged: list[dict[str, Any]] = []
    failed: list[tuple[int, str, str]] = []

    print(f"输入: {in_path}，共 {total} 条链接；从第 {start_idx + 1} 条开始，输出: {out_path}\n", flush=True)

    for k, item in enumerate(todo, start=1):
        if k - 1 < start_idx:
            continue
        url = item["detail_url"]
        sk = item["search_keyword"]
        title = item["title"]
        n_in_batch = k - start_idx
        n_total_in_run = total - start_idx
        print(
            f"[{n_in_batch}/{n_total_in_run}] 第 {k}/{total} 条: {url}",
            flush=True,
        )
        try:
            note_id, xsec = parse_xhs_note_url(url)
        except ValueError as e:
            print(f"  解析链接失败: {e}", flush=True)
            failed.append((k, url, str(e)))
            continue

        if item["note_id_csv"] and item["note_id_csv"].lower() != note_id:
            print(
                f"  注意: URL 中 note_id={note_id} 与 CSV 列 note_id 不一致，以 URL 为准。",
                flush=True,
            )

        try:
            comments = fetch_all_comments(note_id, xsec, HEADERS)
        except Exception as e:
            print(f"  采集失败: {e}", flush=True)
            failed.append((k, url, str(e)))
            time.sleep(2)
            continue

        part = _enrich_rows(
            comments,
            search_keyword=sk,
            note_id=note_id,
            title=title,
            detail_url=url,
        )
        merged.extend(part)
        print(
            f"  本笔记 {len(comments)} 条评论，合并累计 {len(merged)} 行。",
            flush=True,
        )
        if merged:
            _save_merged(merged, out_path)
        time.sleep(0.3)

    # 清理 fetch_all_comments 产生的临时文件
    for tmp in base.glob("xhs_comments_*_temp.csv"):
        try:
            tmp.unlink()
        except OSError:
            pass

    if not merged:
        _save_merged(merged, out_path)
    if failed:
        print(f"\n失败 {len(failed)} 条（行号, URL, 原因）:", flush=True)
        for a, b, c in failed[:20]:
            short = b if len(b) <= 60 else b[:60] + "..."
            print(f"  {a}: {short} -> {c}", flush=True)
        if len(failed) > 20:
            print(f"  ... 另有 {len(failed) - 20} 条", flush=True)
    if merged:
        if failed:
            print(f"结果已保存至 {out_path}（有 {len(failed)} 条链接未成功）。")
        else:
            print("全部完成。")
    else:
        print("未得到任何评论行；请检查链接、鉴权（xhs_comments.py 中 HEADERS）与网络。")


if __name__ == "__main__":
    main()
