import asyncio
import sys

from pathlib import Path
from mcp import Client, StdioServerParameters


# Configure local MCP server
server = StdioServerParameters(
    command=sys.executable,
    args=[str(Path(__file__).with_name("lovable_server.py"))]
)


async def main():

    # Take user input
    prompt = input(
        "Enter application description or press Enter to check previous app: "
    ).strip()

    workspace = ""

    # If user wants to create a new application
    if prompt:

        workspace = input("Enter Workspace ID: ").strip()

        if not workspace:
            print("Workspace ID required")
            return

        confirm = input("Type BUILD to use Lovable credits: ")

        if confirm != "BUILD":
            print("Cancelled")
            return

    print("Connecting to Lovable...")

    # Connect to local MCP server
    async with Client(server) as client:

        # Call MCP tool
        result = await client.call_tool(
            "run_app",
            {
                "prompt": prompt,
                "workspace": workspace
            }
        )

        # Display result
        if result.is_error:

            print(result.content)

        else:

            print(result.structured_content["result"])


# Run host
if __name__ == "__main__":
    asyncio.run(main())