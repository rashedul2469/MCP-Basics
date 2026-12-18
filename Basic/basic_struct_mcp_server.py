from mcp.server import MCPServer
import sys

mcp_calculator=MCPServer("Calculator")
mcp_text = MCPServer("Text Server")

@mcp_calculator.tool()
def add(a: int, b: int) -> int:
    return a + b

@mcp_calculator.tool()
def subtract(a: int, b: int) -> int:
    return a - b

@mcp_calculator.tool()
def multiply(a: int, b: int) -> int:
    return a * b


@mcp_text.tool()
def uppercase(text: str) -> str:
    return text.upper()

@mcp_text.tool()
def lowercase(text: str) -> str:
    return text.lower()

@mcp_text.tool()
def reverse_text(text: str) -> str:
    return text[::-1]

@mcp_text.tool()
def count_characters(text: str) -> int:
    return len(text)

@mcp_text.tool()
def count_words(text: str) -> int:
    return len(text.split())

if __name__ == "__main__":
    if sys.argv[1] == "Calculator":
        mcp_calculator.run()

    elif sys.argv[1] == "Text Server":
        mcp_text.run()