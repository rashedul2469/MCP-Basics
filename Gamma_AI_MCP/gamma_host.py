import asyncio
import sys

from pathlib import Path
from mcp import Client, StdioServerParameters


server = StdioServerParameters(
    command=sys.executable,
    args=[str(Path(__file__).with_name("gamma_server.py"))]
)


async def main():

    topic = input("Enter topic: ")

    number = int(input("Enter number of slides: "))

    if not topic.strip() or number < 1:
        print("Invalid input")
        return

    confirm = input("Use Gamma credits? (yes/no): ")

    if confirm.lower() != "yes":
        return

    async with Client(server) as client:

        print("Generating presentation...")

        result = await client.call_tool(
            "create_presentation",
            {
                "topic": topic,
                "number": number
            }
        )

        if result.is_error:
            print(result.content)

        else:
            print(result.structured_content["result"])


asyncio.run(main())