# 小红书采集 Docker 使用说明

## 镜像信息

- **Docker Hub**: `weige123/redbook-spider:latest`
- **镜像内容**: Python 3.12 + Node.js 20，内置所有项目脚本

## 拉取镜像

```bash
docker pull weige123/redbook-spider:latest
```

## 运行脚本

### 1. 搜索采集 (`xhs_search.py`)

```bash
# 交互模式（推荐）
docker run -it --rm weige123/redbook-spider:latest python3 xhs_search.py

# 命令行 - 关键词
docker run -it --rm weige123/redbook-spider:latest python3 xhs_search.py -k "关键词" -n 5

# 命令行 - URL
docker run -it --rm weige123/redbook-spider:latest python3 xhs_search.py -u "搜索结果页URL" -n 5
```

### 2. 评论采集 (`xhs_comments.py`)

```bash
docker run -it --rm weige123/redbook-spider:latest python3 xhs_comments.py
```

### 3. 批量评论采集 (`detail_comments.py`)

```bash
docker run -it --rm weige123/redbook-spider:latest python3 detail_comments.py
```

## 挂载输出目录

容器内 CSV 默认输出到 `/app/detail_links/`，挂载到本地避免容器退出后丢失：

```bash
# 先在本地创建目录
mkdir -p ./output

# 运行并挂载
docker run -it --rm \
  -v "$PWD/output:/app/detail_links" \
  weige123/redbook-spider:latest \
  python3 xhs_search.py -k "关键词" -n 3
```

生成的 CSV 文件会出现在本地 `./output/` 目录中。

## 自定义输出路径

```bash
docker run -it --rm \
  -v "$PWD/output:/app/detail_links" \
  weige123/redbook-spider:latest \
  python3 xhs_search.py -k "关键词" -o /app/detail_links/result.csv
```

## 注意事项

- **Cookie 有效期**：镜像内的 Cookie/x-s 会过期（通常几小时到一天），过期后报错需重新构建镜像或覆盖文件
- **更新鉴权信息**：修改本地 `xhs_search.py` 或 `xhs_comments.py` 中的 `headers` 和 `cookies` 后，重新构建镜像

```bash
# 修改脚本后重新构建
docker build -t weige123/redbook-spider:latest -f Dockerfile .
```
