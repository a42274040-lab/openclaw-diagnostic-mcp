#!/usr/bin/env python3
"""
MCP Calculator Server
第一个MCP Server示例 - 计算器工具
"""

from mcp.server import Server
from mcp.types import TextContent
import asyncio

# 创建MCP Server实例
app = Server("calculator")

@app.tool()
def add(a: float, b: float) -> TextContent:
    """Add two numbers"""
    result = a + b
    return TextContent(text=f"{a} + {b} = {result}")

@app.tool()
def subtract(a: float, b: float) -> TextContent:
    """Subtract two numbers"""
    result = a - b
    return TextContent(text=f"{a} - {b} = {result}")

@app.tool()
def multiply(a: float, b: float) -> TextContent:
    """Multiply two numbers"""
    result = a * b
    return TextContent(text=f"{a} × {b} = {result}")

@app.tool()
def divide(a: float, b: float) -> TextContent:
    """Divide two numbers"""
    if b == 0:
        return TextContent(text="Error: Cannot divide by zero")
    result = a / b
    return TextContent(text=f"{a} ÷ {b} = {result}")

if __name__ == "__main__":
    # 运行Server
    asyncio.run(app.run())
