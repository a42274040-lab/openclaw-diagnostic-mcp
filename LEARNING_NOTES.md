# MCP Calculator Server - 学习总结

**开发时间：** 2026-03-10 01:56
**耗时：** 20分钟

---

## 代码结构

```python
from mcp.server import Server
from mcp.types import TextContent

# 1. 创建Server实例
app = Server("calculator")

# 2. 定义工具（使用@app.tool()装饰器）
@app.tool()
def add(a: float, b: float) -> TextContent:
    """工具描述"""
    return TextContent(text="结果")

# 3. 运行Server
asyncio.run(app.run())
```

---

## 核心概念

1. **Server**：MCP服务器，承载工具
2. **Tool**：具体功能，AI可调用的方法
3. **TextContent**：返回给AI的文本内容

---

## 关键发现

MCP Server开发非常简单：
- 几行代码就能创建一个工具
- 自动处理协议通信
- 类型注解自动生成工具描述

---

## 下一步

1. 测试运行这个Server
2. 开发更复杂的工具
3. 集成到实际场景
