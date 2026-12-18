from mcp.server import MCPServer
from pptx import Presentation

presentation = Presentation("data.pptx")
mcp = MCPServer("PowerPoint_Operation")


# Count total slides
@mcp.tool()
def count_slides() -> int:
    return len(presentation.slides)


# Return all slide titles
@mcp.tool()
def print_titles() -> str:
    title_names = ""

    for slide in presentation.slides:
        if slide.shapes.title is not None:
            title_names += slide.shapes.title.text + "\n"

    return title_names


# Return specific slide content
@mcp.tool()
def print_slide(a: int) -> str:
    slide_text = ""

    for shape in presentation.slides[a].shapes:
        if shape.has_text_frame:
            slide_text += shape.text + "\n"

    return slide_text


# Return text from all slides
@mcp.tool()
def print_all_slides() -> str:
    all_text = ""

    for slide in presentation.slides:
        for shape in slide.shapes:
            if shape.has_text_frame:
                all_text += shape.text + "\n"

    return all_text


# Create a new PowerPoint presentation
@mcp.tool()
def create_slide(title: str, content: str) -> str:
    new_presentation = Presentation()

    slide = new_presentation.slides.add_slide(
        new_presentation.slide_layouts[1]
    )

    slide.shapes.title.text = title
    slide.placeholders[1].text = content

    new_presentation.save("created.pptx")

    return "PowerPoint presentation created successfully"


if __name__ == "__main__":
    mcp.run()