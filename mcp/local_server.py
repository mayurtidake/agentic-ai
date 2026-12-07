from fastmcp import FastMCP


mcp = FastMCP("local-demo")


@mcp.tool
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


@mcp.tool
def get_weather(city: str) -> str:
    """Return a sample weather report for a city."""
    return f"It's always sunny in {city}!"


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000, path="/mcp")
