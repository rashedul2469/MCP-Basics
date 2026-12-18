## What is MCP?

Model Context Protocol (MCP) is an open communication
protocol that standardizes how AI applications connect
with external tools and data sources, such as Excel
spreadsheets, Word documents, PowerPoint presentations,
databases, and APIs.

## Why Do We Need MCP?

Without MCP, applications often require separate custom
integrations for different external tools and data sources.


### Without MCP

```mermaid
graph LR
    A[AI Application 1] --> D[Excel]
    A --> E[Word]
    A --> F[Database]

    B[AI Application 2] --> D
    B --> E
    B --> F

    C[AI Application 3] --> D
    C --> E
    C --> F
```

Each application may require its own custom integration
for every external resource.

### With MCP

```mermaid
graph LR
    A[AI Host] --> C1[MCP Client 1]
    A --> C2[MCP Client 2]
    A --> C3[MCP Client 3]

    C1 <-->|MCP| S1[Excel MCP Server]
    C2 <-->|MCP| S2[Word MCP Server]
    C3 <-->|MCP| S3[Database MCP Server]

    S1 --> D[Excel]
    S2 --> E[Word]
    S3 --> F[Database]
```

MCP provides a standardized communication interface,
reducing the need for custom integrations and allowing
servers to be reused across compatible applications.

### Architecture

```mermaid
flowchart TD
    H["MCP Host "]
    H --> C1["MCP Client"]
    H --> C2["MCP Client"]
    C1 <-->|MCP over stdio| S1["Server A"]
    C2 <-->|MCP over stdio| S2["Server B"]
    S1 --> T1["Python tools"]
    S2 --> T2["Python tools"]
    T2 --> F["Files or other data"]
```

Each client connection communicates with one server. A host may manage multiple client connections, and a server may expose multiple tools.

## Project structure

A suggested repository layout is shown below. Adjust the folder names or script names to match your local project.

```text
MCP-Basics/
├── README.md
├── basic_struct_mcp_server.py
├── basic_struct_mcp_host.py
├── Excel/
│   ├── data.xlsx
│   ├── excel_server.py
│   └── excel_host.py
├── Word/
│   ├── data.docx
│   ├── word_server.py
│   └── word_host.py
└── PowerPoint/
    ├── data.pptx
    ├── ppt_server.py
    └── ppt_host.py
```

## Installation

### Requirements

- Python 3.11 or later
- MCP Python SDK v2
- PyCharm, VS Code, or Jupyter Notebook

### Install dependencies

```bash
python -m pip install "mcp[cli]" openpyxl python-docx python-pptx
```

This project was developed using Python 3.14.

## Running the examples

Run the **host** script from the directory containing its server script and input file. With stdio transport, the client starts the server process automatically; you do not need to run the server separately.

### Calculator and text processing

```bash
python basic_struct_mcp_host.py
```

For a two-server example using one server script, the host supplies a command-line argument to select which server instance to run.

### Excel

```bash
cd Excel
python excel_host.py
```

The server opens `data.xlsx` and reads from the designated worksheet. Excel cell addresses such as `B2` and column letters such as `D` are passed as tool arguments.

### Word

```bash
cd Word
python word_host.py
```

Run this example from the repository root before changing directories. The server opens `data.docx`. Paragraph and table indexes begin at zero. Body paragraphs and text inside tables are accessed separately.

### PowerPoint

```bash
cd PowerPoint
python ppt_host.py
```

Run this example from the repository root. The server opens `data.pptx`. Slide indexes begin at zero. The creation tool saves a separate file named `created.pptx` and may overwrite that generated file if called again.

## Example MCP tool

A simple calculator tool on the server:

```python
from mcp.server import MCPServer

mcp = MCPServer("Calculator")


@mcp.tool()
def add(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    mcp.run()
```

A client inside the host can call the tool and display the response:

```python
result = await client.call_tool("add", {"a": 20, "b": 5})
print(result.structured_content["result"])
```

Expected output:

```text
25
```

Tool arguments are dictionaries. Return results from server tools and print them in the host, rather than using ordinary `print()` statements inside a stdio server.

## Project Scope

This project demonstrates the fundamental concepts of MCP
using Python-based hosts, clients, and servers.

The current implementation calls MCP tools directly from
Python without integrating an application. The project is intended
for learning and experimentation.



## References

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [MCP Python SDK documentation](https://py.sdk.modelcontextprotocol.io/)
- [openpyxl documentation](https://openpyxl.readthedocs.io/)
- [python-docx documentation](https://python-docx.readthedocs.io/)
- [python-pptx documentation](https://python-pptx.readthedocs.io/)
