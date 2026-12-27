from mcp.server import MCPServer
from openpyxl import load_workbook

workbook = load_workbook("data.xlsx")
sheet = workbook["Students"]

mcp = MCPServer("Excel_Operation")


@mcp.tool()
def print_sheet() -> str:
    """Return all worksheet names from the Excel file."""

    sheet_names = ""

    for sheetname in workbook.sheetnames:
        sheet_names += sheetname + " "

    return sheet_names


@mcp.tool()
def print_header() -> str:
    """Return all column headers from the Students worksheet."""

    header_names = ""

    for header_item in sheet[1]:
        header_names += str(header_item.value) + " "

    return header_names


@mcp.tool()
def print_row(a: int) -> str:
    """Return all values from a specific Excel row number."""

    row_names = ""

    for row_item in sheet[a]:
        row_names += str(row_item.value) + " "

    return row_names


@mcp.tool()
def print_column(a: str) -> str:
    """Return all values from a specified Excel column such as A or B."""

    column_names = ""

    for column_item in sheet[a]:
        column_names += str(column_item.value) + " "

    return column_names


@mcp.tool()
def print_cell(a: str) -> str:
    """Return the value of a specific Excel cell such as A1 or B2."""

    return str(sheet[a].value)


if __name__ == "__main__":
    mcp.run()