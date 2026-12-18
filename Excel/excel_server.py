from mcp.server import MCPServer
from openpyxl import load_workbook

workbook = load_workbook("data.xlsx")
sheet = workbook["Students"]
mcp=MCPServer("Excel_Operation")

# return all sheetnames
@mcp.tool()
def print_sheet()->str:
    sheet_names=""
    for sheetnames in workbook.sheetnames:
        sheet_names+=sheetnames+" "
    return  sheet_names


# return header
@mcp.tool()
def print_header()->str:
    header_names=""
    for header_item in sheet["1"]:
        header_names+=header_item.value+" "
    return header_names


# return specific row
@mcp.tool()
def print_row(a:str)->str:
    row_names="";
    for row_item in sheet[a]:
        row_names+=str(row_item.value)+" "
    return row_names


# return specific column
@mcp.tool()
def print_column(a:str)->str:
    column_names="";
    for column_item in sheet[a]:
        column_names+=str(column_item.value)+" "
    return column_names


# print specific cell
@mcp.tool()
def print_cell(a: str) -> str:
    cell_item = sheet[a]
    return str(cell_item.value)


if __name__ == "__main__":
    mcp.run()