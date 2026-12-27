import asyncio
from mcp import Client

server = "https://learn.microsoft.com/api/mcp"


async def main():

    async with Client(server) as client:

        question = input("Enter your question: ")

        result = await client.call_tool(
            "microsoft_docs_search",
            {"query": question}
        )

        if result.is_error:
            print(result.content)
            return

        data = result.structured_content["results"]

        for item in data:
            print("Title:", item["title"])
            print("Content:", item["content"])
            print()


asyncio.run(main())