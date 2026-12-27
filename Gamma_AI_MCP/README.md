# PowerPoint Generation with Gamma AI and MCP

This project demonstrates how to generate a PowerPoint presentation from a topic and a slide count using Python, the Model Context Protocol (MCP), and the Gamma API.

## What is Gamma AI?

Gamma is an AI presentation builder that generates slide content and layouts from a text prompt. In this project, Gamma creates the presentation and Python downloads the finished PowerPoint file.

## Why use MCP?

A local MCP server exposes the entire workflow through a single tool, `create_presentation`. Any compatible MCP host can call this tool without implementing Gamma authentication, status checks, or file downloads.

## Architecture

```mermaid
flowchart TD
    subgraph H["Python host"]
        U["Topic and slide count"] --> C["MCP client"]
    end
    C <-->|MCP over stdio| S["Local MCP server"]
    S <-->|REST API over HTTPS| G["Gamma AI"]
    S --> F["PowerPoint file"]
```

The MCP client communicates with the local server through standard input and output (stdio). The local server communicates with Gamma through its REST API using an API key.

## Project structure

```text
Gamma/
├── README.md
├── gamma_host.py
├── gamma_server.py
├── .gitignore
├── .env             # Local API key
└── output/          # Generated presentations
```

## Installation

### Requirements

- Python 3.14 was used for development.
- MCP Python SDK v2
- A Gamma account with API access and available credits

### Install dependencies

```bash
python -m pip install "mcp==2.4.1" requests python-dotenv
```

### Configure the API key

Create a `.env` file in the same directory as `gamma_server.py` and add your Gamma API key.

```dotenv
GAMMA_API_KEY=your_gamma_api_key_here
```

Keep `.env` and `output/` in `.gitignore` so they remain local.

## Running the example

From the repository root, run the host script.

```bash
cd Gamma
python gamma_host.py
```

### Example input

```text
Enter topic: Introduction to Model Context Protocol
Enter number of slides: 5
Use Gamma credits? (yes/no): yes
```

### Example output

```text
Generating presentation...
D:\MCP-Basics\Gamma\output\slides_1798372800.pptx
```

The host displays the full path to the generated file. The filename includes a timestamp.

## How it works

1. The host collects the topic and slide count and asks for confirmation before using Gamma credits.
2. The MCP client starts the local server and calls `create_presentation`.
3. The server sends a `POST` request to Gamma with the topic, slide count, and PowerPoint export settings.
4. Gamma returns a `generationId` that identifies the presentation request.
5. The server waits five seconds before each `GET` request and checks the same job up to 60 times.
6. When generation completes, the server downloads the file from `exportUrl`, saves it in `output/`, and returns the file path to the host.

If the checks end while Gamma is still working, check Gamma before starting another request. A new generation may use additional credits.

## Example MCP tool

The server registers a tool that accepts a topic and a slide count. The following excerpt shows its definition.

```python
@mcp.tool()
def create_presentation(topic: str, number: int) -> str:
    """Create a PowerPoint presentation using Gamma AI."""
    ...
```

Inside the host, the connected client calls the tool with a dictionary of arguments.

```python
result = await client.call_tool(
    "create_presentation",
    {
        "topic": "Introduction to Model Context Protocol",
        "number": 5
    }
)
```

The full implementation is available in [gamma_server.py](./gamma_server.py) and [gamma_host.py](./gamma_host.py).

## Project scope

The earlier PowerPoint example uses `python-pptx` to build slides in Python. In this example, Gamma generates the text and layout. The current configuration requests a presentation without images and exports it as a `.pptx` file.

## References

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/)
- [Gamma API documentation](https://developers.gamma.app/)
