import asyncio
import sys

import mcp
from mcp import Client, StdioServerParameters

server = StdioServerParameters(
    command=sys.executable,
    args=["excel_server.py","Excel_Operation"]
)

async def main():
    async with Client(server) as client:
        result1=await client.call_tool("print_sheet",{})
        result2=await client.call_tool("print_header",{})
        result3=await client.call_tool("print_row",{"a":"3"})
        result4=await client.call_tool("print_column",{"a":"D"})
        result5=await client.call_tool("print_cell",{"a":"C3"})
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