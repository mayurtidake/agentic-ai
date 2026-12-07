import asyncio
from pathlib import Path

from langchain.mcp import MCPAdapter


async def main() -> None:
    server_path = Path(__file__).with_name("local_server.py")
    adapter = MCPAdapter("http://127.0.0.1:8000/mcp")
    tools = await adapter.list_tools()

    print("Discovered tools:", ", ".join(sorted(tool.name for tool in tools)))

    add_tool = next((tool for tool in tools if tool.name == "add"), None)
    if add_tool is None:
        raise RuntimeError("The local MCP server did not expose the 'add' tool.")

    result = await add_tool.ainvoke({"a": 5, "b": 10})
    print("add(5, 10) =", result)


if __name__ == "__main__":
    asyncio.run(main())