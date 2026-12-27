import asyncio
import json

from pathlib import Path
from mcp import Client
from mcp.client.oauth import BrowserAuth
from mcp.server import MCPServer


# Create MCP server
mcp = MCPServer("Lovable")

# File for saving project information
saved = Path(__file__).with_name("last_build.json")


# Convert Lovable response into dictionary
def read_reply(result):

    if result.is_error:
        raise ValueError(result.content[0].text)

    if result.structured_content:
        return result.structured_content

    return json.loads(result.content[0].text)


# MCP tool
@mcp.tool()
async def run_app(prompt: str, workspace: str) -> str:
    """Create a new application or check an existing application."""

    # OAuth authentication
    auth = BrowserAuth("Lovable Practice")

    url = "https://mcp.lovable.dev"

    # Connect to Lovable MCP server
    async with Client(url, auth=auth) as lovable:

        # Discover available tools
        tools = await lovable.list_tools()

        fields = {}

        for tool in tools.tools:

            fields[tool.name] = tool.input_schema.get(
                "properties", {}
            )

        # Create a new application
        if prompt:

            message = prompt

            schema = fields["create_project"]["initial_message"]

            if "text" in schema.get("properties", {}):

                message = {"text": prompt}

            result = await lovable.call_tool(
                "create_project",
                {
                    "workspace_id": workspace,
                    "initial_message": message
                }
            )

            job = read_reply(result)

            if not job.get("message_id"):
                return "Check Lovable before retrying: " + str(job)

            # Save project information
            saved.write_text(
                json.dumps(job),
                encoding="utf-8"
            )

        # Read previous application information
        else:

            if not saved.exists():
                return "No previous application found."

            job = json.loads(
                saved.read_text(encoding="utf-8")
            )

        # Prepare arguments for checking status
        args = {
            "message_id": job["message_id"]
        }

        if "project_id" in fields["get_message"]:

            args["project_id"] = (
                job.get("project_id")
                or job.get("id")
                or job["projectId"]
            )

        editor = job.get("editor_url") or "https://lovable.dev"

        # Check application generation status
        for i in range(60):

            result = await lovable.call_tool(
                "get_message",
                args
            )

            data = read_reply(result)

            response = data.get("response") or {}

            status = (
                response.get("status")
                or data.get("status", "in_progress")
            )

            # Application completed
            if status == "completed":

                link = job.get("preview_url") or editor

                return "Application created: " + link

            # Requires user approval
            if (
                status == "awaiting_input"
                or data.get("queue_pause_reason") == "hitl_tool"
            ):

                return "Review the request in Lovable: " + editor

            # Application generation failed
            if status in ("error", "stopped", "failed"):

                return "Generation stopped: " + editor

            # Wait for 10 seconds
            await asyncio.sleep(10)

        return "Still generating. Run again and press Enter."


# Run MCP server
if __name__ == "__main__":
    mcp.run()