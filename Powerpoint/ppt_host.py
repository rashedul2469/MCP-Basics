import asyncio
import sys
from mcp import Client, StdioServerParameters

server = StdioServerParameters(
    command=sys.executable,
    args=["ppt_server.py"]
)

async def main():
    async with Client(server) as client:

        result1 = await client.call_tool("count_slides", {})

        result2 = await client.call_tool("print_titles", {})

        result3 = await client.call_tool("print_slide", {"a": 0})

        result4 = await client.call_tool("print_all_slides", {})

        result5 = await client.call_tool(
            "create_slide",
            {
                "title": "Introduction to MCP",
                "content": "MCP connects AI applications with external tools."
            }
        )

        print(result1.structured_content["result"])
        print("\n")
        print(result2.structured_content["result"])
        print("\n")
        print(result3.structured_content["result"])
        print("\n")
        print(result4.structured_content["result"])
        print("\n")
        print(result5.structured_content["result"])


asyncio.run(main())