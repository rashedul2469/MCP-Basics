# Web Application Generation with Lovable AI and MCP

This project demonstrates how to create a web application from a text prompt using Python, the Model Context Protocol (MCP), and Lovable AI. You can also check the progress of your latest build from the terminal.

## What is Lovable AI?

Lovable is an AI application builder that turns a description into a web application. In this example, you describe the features you want, and Lovable generates a project you can preview and edit.

## Why use MCP?

The Python host calls one local tool, `run_app`. The local server also acts as an MCP client when it connects to Lovable’s remote server. It discovers the available tools, inspects their input requirements, and calls `create_project` and `get_message`.

## Architecture

```mermaid
flowchart TD
    subgraph H["Python host"]
        U["User input"] --> C["Local MCP client"]
    end
    subgraph S["Local Python server"]
        T["run_app tool"] <--> R["Remote MCP client"]
    end
    C <-->|MCP over stdio| T
    T <-->|Save or load build details| F["last_build.json"]
    R <-->|MCP over HTTPS with OAuth| L["Lovable MCP server"]
```

The host starts the local server through standard input and output (stdio). The local server connects to Lovable over HTTPS and returns a status message or project link to the host.

## Project structure

```text
Lovable/
├── README.md
├── lovable_host.py
├── lovable_server.py
├── .gitignore
└── last_build.json    # Created locally after a new build starts
```

## Installation

### Requirements

- Python 3.14 was used for development.
- MCP Python SDK v2
- A Lovable account with workspace access and available credits
- A web browser for OAuth authorization

### Install dependencies

```bash
python -m pip install "mcp==2.4.1"
```

### Configure authentication

The server uses `BrowserAuth` to connect to `https://mcp.lovable.dev`. When prompted, sign in through your browser and review the requested permissions. This example requires no API key in a `.env` file.

## Running the example

From the repository root, run the host script.

```bash
cd Lovable
python lovable_host.py
```

### Example input

Enter the description on one line. Replace `your_workspace_id` with the ID of the Lovable workspace where you want to create the project. Type `BUILD` in uppercase to confirm credit use.

```text
Enter application description or press Enter to check previous app: Create a to-do app with task editing, search, and local storage.
Enter Workspace ID: your_workspace_id
Type BUILD to use Lovable credits: BUILD
```

### Example output

```text
Connecting to Lovable...
Application created: https://id-preview--<project-id>.lovable.app
```

The URL above is illustrative. When the build completes, the host displays the preview link if available or the editor link otherwise.

### Check the previous build

Run `python lovable_host.py` again and **press Enter at the first prompt**. The server reads the saved identifiers from `last_build.json` and checks the existing build. Entering a new description and confirming with `BUILD` starts a separate project.

## How it works

1. The host collects the application description, workspace ID, and credit confirmation.
2. The MCP client starts the local server and calls `run_app`.
3. The server connects to Lovable and calls `list_tools()` to inspect the inputs each remote tool accepts.
4. For a new build, the server calls `create_project` and saves the initial response in `last_build.json` when it receives a message ID.
5. The server calls `get_message` up to 60 times, waiting 10 seconds between checks.
6. The host displays the result. If Lovable needs a decision, open the editor link to review the request. If the build is still running, check it again using the previous-build option.

## Example MCP tool

The local server registers an asynchronous tool that accepts two strings and returns a message.

```python
@mcp.tool()
async def run_app(prompt: str, workspace: str) -> str:
    """Create a new application or check an existing application."""
    ...
```

Inside the host, the connected client passes the user’s input as a dictionary.

```python
result = await client.call_tool(
    "run_app",
    {"prompt": prompt, "workspace": workspace}
)
```

The full implementation is available in [lovable_server.py](./lovable_server.py) and [lovable_host.py](./lovable_host.py).

## Project scope

The project creates and checks Lovable builds. Publishing remains a separate step. The local file `last_build.json` stores the initial response for the latest saved build. Its status may be outdated, so use the host to check progress. Keep this file in `.gitignore` because it contains workspace and project details.

## References

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/)
- [Lovable MCP server](https://docs.lovable.dev/integrations/lovable-mcp-server)
