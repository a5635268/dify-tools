# Dify Tools

Dify 工具集合，提供各类可集成到 Dify 平台的自定义插件。

## 项目列表

### [weather-env](./weather-env/) - 天气查询插件

基于 FastAPI + localtunnel + Dify 的自定义天气查询插件。

**特性：**
- 支持 38 个中国主要城市天气查询
- Bearer Token 身份验证
- CLI 命令行工具
- 可直接集成到 Dify 平台

```bash
# 快速使用
cd weather-env
uv run python cli.py weather --city 北京
```

---

## 许可证

MIT