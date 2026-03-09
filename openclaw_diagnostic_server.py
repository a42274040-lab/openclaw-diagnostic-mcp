#!/usr/bin/env python3
"""
OpenClaw Diagnostic MCP Server
为OpenClaw提供诊断功能的MCP Server
"""

from mcp.server import Server
from mcp.types import TextContent
import asyncio
import subprocess
import os

app = Server("openclaw-diagnostic")

@app.tool()
def check_gateway_status() -> TextContent:
    """Check if OpenClaw Gateway is running"""
    try:
        result = subprocess.run(
            ["openclaw", "status"],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            return TextContent(text="✅ Gateway is running\n\n" + result.stdout[:500])
        else:
            return TextContent(text="❌ Gateway is not running\n\n" + result.stderr[:500])
    except Exception as e:
        return TextContent(text=f"❌ Error checking gateway: {str(e)}")

@app.tool()
def check_port_occupied(port: int = 3000) -> TextContent:
    """Check if a port is occupied"""
    try:
        result = subprocess.run(
            ["lsof", "-i", f":{port}"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.stdout:
            return TextContent(text=f"⚠️ Port {port} is occupied:\n\n{result.stdout[:800]}")
        else:
            return TextContent(text=f"✅ Port {port} is free")
    except Exception as e:
        return TextContent(text=f"❌ Error checking port: {str(e)}")

@app.tool()
def view_recent_logs(lines: int = 50) -> TextContent:
    """View recent OpenClaw logs"""
    log_path = os.path.expanduser("~/.openclaw/logs/gateway.log")
    try:
        result = subprocess.run(
            ["tail", "-n", str(lines), log_path],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            return TextContent(text=f"📋 Recent {lines} lines of logs:\n\n```\n{result.stdout[:1500]}\n```")
        else:
            return TextContent(text=f"❌ Cannot read logs: {result.stderr}")
    except Exception as e:
        return TextContent(text=f"❌ Error reading logs: {str(e)}")

@app.tool()
def diagnose_common_issues() -> TextContent:
    """Diagnose common OpenClaw issues"""
    issues = []
    
    # Check 1: Port 3000
    try:
        result = subprocess.run(["lsof", "-i", ":3000"], capture_output=True, text=True, timeout=3)
        if result.stdout:
            issues.append("⚠️ Port 3000 is occupied. This may prevent Gateway from starting.")
    except:
        pass
    
    # Check 2: Gateway process
    try:
        result = subprocess.run(["pgrep", "-f", "openclaw.*gateway"], capture_output=True, text=True, timeout=3)
        if not result.stdout:
            issues.append("❌ Gateway process is not running.")
    except:
        pass
    
    if not issues:
        return TextContent(text="✅ No common issues detected. OpenClaw appears to be healthy!")
    
    return TextContent(text="🔍 Diagnosis Results:\n\n" + "\n\n".join(issues) + "\n\n💡 Try: kill -9 $(lsof -i :3000 | awk 'NR==2{print $2}') to free the port")

if __name__ == "__main__":
    asyncio.run(app.run())
