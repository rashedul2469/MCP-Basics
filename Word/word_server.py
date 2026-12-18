from mcp.server import MCPServer
from docx import Document

document = Document("data.docx")
mcp = MCPServer("Word_Operation")


# Return all body paragraphs
@mcp.tool()
def print_document() -> str:
    document_text = ""

    for paragraph in document.paragraphs:
        document_text += paragraph.text + "\n"

    return document_text


# Return specific paragraph
@mcp.tool()
def print_paragraph(a: int) -> str:
    paragraph_text = document.paragraphs[a].text

    return paragraph_text


# Count paragraphs
@mcp.tool()
def count_paragraphs() -> int:
    return len(document.paragraphs)


# Return all section headings
@mcp.tool()
def print_headings() -> str:
    heading_names = ""

    for paragraph in document.paragraphs:
        if paragraph.style.name.startswith("Heading"):
            heading_names += paragraph.text + "\n"

    return heading_names


# Count words in body paragraphs
@mcp.tool()
def count_words() -> int:
    total_words = 0

    for paragraph in document.paragraphs:
        total_words += len(paragraph.text.split())

    return total_words


# Return specific table
@mcp.tool()
def print_table(a: int) -> str:
    table_text = ""

    for row in document.tables[a].rows:
        for cell in row.cells:
            table_text += cell.text + " "

        table_text += "\n"

    return table_text


if __name__ == "__main__":
    mcp.run()