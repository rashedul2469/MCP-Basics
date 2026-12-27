import asyncio
import sys
from mcp import Client, StdioServerParameters

server = StdioServerParameters(
    command=sys.executable,
    args=["excel_server.py"]
)

async def main():
    async with Client(server) as client:

        result = await client.list_tools()

        for tool in result.tools:
            print("Tool Name:", tool.name)
            print("Description:", tool.description)
            print("Parameters:", tool.input_schema)
            print("\n")

asyncio.run(main())