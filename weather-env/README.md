# 天气查询插件

基于 FastAPI + localtunnel + Dify 的自定义天气查询插件，无需服务器，快速部署。

## 技术栈

- **FastAPI** - 高性能 Web 框架
- **uvicorn** - ASGI 服务器
- **requests** - HTTP 请求库
- **localtunnel** - 公网穿透工具
- **cmd-manager** - CLI 命令行工具

## 快速开始

### 1. 初始化项目

```bash
# 初始化项目（会自动创建 pyproject.toml）
uv init

# 直接添加依赖（uv 会自动创建 .venv 并安装，无需手动激活）
uv add fastapi uvicorn requests cmd-manager

# 运行你的程序
uv run main.py

# 安装内网穿透工具
npm install -g localtunnel
```

### 2. 启动服务

```bash
uv run main.py
```

服务将运行在 `http://0.0.0.0:8081`

### 3. 公网穿透（可选）

```bash
lt --port 8081
```

## 功能特性

- 支持 38 个中国主要城市天气查询
- Bearer Token 身份验证
- 返回自然语言格式天气信息
- 可直接集成到 Dify 平台
- 命令行工具快速查询

---

## 使用方式

### 方式一：CLI 命令行工具（推荐）

```bash
# 查询天气
uv run python cli.py weather --city 北京

# 简写形式
uv run python cli.py weather -c 上海

# 指定 token 和 URL
uv run python cli.py weather --city 广州 --token caiwent
uv run python cli.py weather -c 深圳 -u http://localhost:8081

# 查看帮助
uv run python cli.py --help
uv run python cli.py weather --help
```

### 方式二：HTTP API

```bash
curl -X POST http://localhost:8081/weather \
  -H "Authorization: Bearer caiwent" \
  -H "Content-Type: application/json" \
  -d '{"location": "北京"}'
```

**响应示例：**
```json
"北京今天是晴，温度 32℃/22℃"
```

### 方式三：Dify 插件集成

将天气服务配置为 Dify 插件，通过自然语言对话查询天气。

---

## 支持的城市

北京、上海、广州、深圳、杭州、成都、武汉、西安、南京、重庆、天津、苏州、郑州、长沙、青岛、大连、宁波、厦门、福州、济南、合肥、南昌、昆明、南宁、贵阳、哈尔滨、长春、沈阳、石家庄、太原、呼和浩特、乌鲁木齐、拉萨、兰州、西宁、银川、海口、三亚

---

## 项目结构

```
weather-env/
├── main.py           # FastAPI 服务主文件
├── cli.py            # CLI 命令行入口
├── scripts/
│   ├── __init__.py   # 脚本包
│   └── weather.py    # 天气查询命令类
├── pyproject.toml    # 项目配置和依赖
├── uv.lock           # 依赖锁定文件
└── README.md         # 项目说明
```

---

## 配置说明

| 配置项 | 默认值 | 说明 |
|--------|--------|------|
| PORT | 8081 | 服务端口 |
| VALID_TOKEN | caiwent | 身份验证令牌 |

---

## CLI 命令参数

| 参数 | 简写 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| --city | -c | 是 | - | 城市名称 |
| --token | -t | 否 | caiwent | API 认证令牌 |
| --url | -u | 否 | http://localhost:8081 | 天气服务地址 |

---



## 许可证

MIT
