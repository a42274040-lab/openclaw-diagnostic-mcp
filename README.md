# OpenClaw Diagnostic MCP Server

A Model Context Protocol (MCP) server for OpenClaw diagnostics and troubleshooting.

## Features

- **Gateway Status Check** - Check if OpenClaw Gateway is running
- **Port Occupancy Check** - Check if specific ports are occupied
- **Log Viewer** - View recent OpenClaw logs
- **Common Issues Diagnosis** - Automatically diagnose common problems

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/openclaw-diagnostic-mcp.git
cd openclaw-diagnostic-mcp

# Install dependencies
uv pip install mcp

# Or use pip
pip install mcp
```

## Usage

### Standalone

```bash
python openclaw_diagnostic_server.py
```

### With OpenClaw

Add to your `openclaw.json`:

```json
{
  "mcpServers": {
    "openclaw-diagnostic": {
      "command": "python",
      "args": ["/path/to/openclaw_diagnostic_server.py"]
    }
  }
}
```

## Available Tools

### check_gateway_status()
Check if OpenClaw Gateway is running.

### check_port_occupied(port: int)
Check if a specific port is occupied (default: 3000).

### view_recent_logs(lines: int)
View recent OpenClaw logs (default: 50 lines).

### diagnose_common_issues()
Automatically diagnose common OpenClaw issues.

## Example Usage

```
User: "My OpenClaw Gateway won't start"
AI: "Let me check the status..." (calls check_gateway_status)
AI: "I found the issue - port 3000 is occupied by another process."
```

## Requirements

- Python 3.11+
- mcp >= 1.26.0
- OpenClaw installed

## License

MIT

## Contributing

Pull requests are welcome. For major changes, please open an issue first.

## Acknowledgments

- Built with [MCP SDK](https://github.com/modelcontextprotocol)
- Inspired by the OpenClaw community
