# OpenClaw Diagnostic MCP Server

## 功能
为OpenClaw提供诊断功能的MCP Server，帮助用户排查问题。

## 工具列表

### check_gateway_status()
检查OpenClaw Gateway是否运行

### check_port_occupied(port)
检查指定端口是否被占用
- 参数：port (默认3000)

### view_recent_logs(lines)
查看最近的OpenClaw日志
- 参数：lines (默认50行)

### diagnose_common_issues()
诊断常见问题
- 端口占用
- Gateway进程状态

## 使用场景

**场景1：Gateway启动失败**
```
User: Gateway启动不了
AI: 让我检查一下... (调用check_gateway_status)
AI: 发现端口3000被占用，这是常见问题...
```

**场景2：排查问题**
```
User: OpenClaw有问题
AI: 我来诊断一下... (调用diagnose_common_issues)
AI: 发现以下问题：...
```

## 运行方式

```bash
uv run openclaw_diagnostic_server.py
```

## 集成到OpenClaw

在 `openclaw.json` 中添加：
```json
{
  "mcpServers": {
    "openclaw-diagnostic": {
      "command": "uv",
      "args": ["run", "/path/to/openclaw_diagnostic_server.py"]
    }
  }
}
```
