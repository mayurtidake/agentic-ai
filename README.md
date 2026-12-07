# agentic-ai
An extensible LLM-powered AI agent integrating intelligent tool execution and Model Context Protocol (MCP) to connect language models with external tools, services, and data sources.

## Run the local MCP smoke test

The local FastMCP server exposes `add` and `get_weather` over stdio. The smoke-test
client starts the server as a subprocess, discovers its tools, and calls `add`
without requiring a remote endpoint or LLM credentials:

```powershell
.\.venv\Scripts\python.exe .\mcp\mcp1.py
```

To launch the server for an MCP client that supports stdio, configure its command
as `.venv\Scripts\python.exe` and its argument as `mcp\local_server.py`.
