# 小红书搜索采集脚本 使用说明

## 功能

根据关键词或搜索结果页 URL，翻页采集小红书的笔记详情页链接（含 `note_id`、标题），并保存为 CSV 文件。

## 环境依赖

- Python 3.8+
- `requests` 库

```bash
pip install requests
```

## 运行方式

### 1. 交互模式（推荐）

直接在终端运行脚本，根据提示输入即可：

```bash
python xhs_search.py
```

示例交互：

```
============================================================
  小红书搜索 · 交互模式
============================================================

请粘贴搜索结果页 URL，或直接输入关键词：
  (例如: https://www.xiaohongshu.com/search_result/?keyword=...)

URL / 关键词: https://www.xiaohongshu.com/search_result/?keyword=taptap%25E5%2592%258Csteam%25E5%258C%25BA%25E5%2588%25AB&source=web_search_result_notes&type=51
  → 解析: 关键词=taptap和steam区别, note_type=51, sort=general
翻页数 (默认 10): 5
```

### 2. 命令行模式 - URL

```bash
python xhs_search.py -u "https://www.xiaohongshu.com/search_result/?keyword=xxx&source=web_search_result_notes&type=51"
```

常用选项：

| 参数 | 说明 |
|------|------|
| `-u`, `--url` | 小红书搜索结果页完整 URL |
| `-n`, `--pages` | 翻页数，默认 10 |
| `-o`, `--output` | 输出 CSV 路径（可选，默认带时间戳自动命名） |

### 3. 命令行模式 - 关键词

```bash
python xhs_search.py -k "taptap和steam区别" -n 5
```

| 参数 | 说明 |
|------|------|
| `-k`, `--keyword` | 搜索关键词 |
| `-n`, `--pages` | 翻页数，默认 10 |
| `-o`, `--output` | 输出 CSV 路径（可选） |

## URL 从哪里来？

1. 在浏览器打开 [小红书搜索页](https://www.xiaohongshu.com/search_result/)
2. 输入关键词搜索
3. 选择你要的筛选条件（如"最热"、"最新"等）
4. 复制浏览器地址栏的完整 URL
5. 粘贴到脚本中

## Cookie 更新

脚本中的 `headers` 和 `cookies` 由浏览器会话签发，**过期后（通常几小时到一天）需要更新**：

1. 打开浏览器开发者工具（F12）→ Network 标签
2. 在小红书页面随便操作一下，找到任意发往 `edith.xiaohongshu.com` 的请求
3. 从请求头中复制以下字段，替换脚本中对应的值：
   - `x-s`
   - `x-s-common`
   - `x-t`
   - `x-b3-traceid`
   - 所有 `cookies`

## 输出示例

生成的 CSV 文件格式：

| search_keyword | note_id | title | detail_url |
|---|---|---|---|
| taptap和steam区别 | 6945a2c0000000001e038a6b | TapTap和Steam到底有什么区别？ | https://www.xiaohongshu.com/explore/6945a2c0000000001e038a6b |

CSV 使用 UTF-8-BOM 编码，Excel 直接双击打开不会乱码。
