import asyncio
import sys
from mcp import Client, StdioServerParameters

server = StdioServerParameters(
    command=sys.executable,
    args=["word_server.py"]
)

async def main():
    async with Client(server) as client:
        result1 = await client.call_tool("print_document", {})
        result2 = await client.call_tool("print_paragraph", {"a": 2})
        result3 = await client.call_tool("count_paragraphs", {})
        result4 = await client.call_tool("print_headings", {})
        result5 = await client.call_tool("count_words", {})
        result6 = await client.call_tool("print_table", {"a": 0})

        print("Document:", result1.structured_content["result"])
        print("\n")
        print("Paragraph:", result2.structured_content["result"])
        print("\n")
        print("Total Paragraphs:", result3.structured_content["result"])
        print("\n")
        print("Headings:", result4.structured_content["result"])
        print("\n")
        print("Total Words:", result5.structured_content["result"])
        print("\n")
        print("Table:", result6.structured_content["result"])


asyncio.run(main())