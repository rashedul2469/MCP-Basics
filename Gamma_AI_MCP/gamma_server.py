import time
import requests

from pathlib import Path
from dotenv import dotenv_values
from mcp.server import MCPServer


# Create MCP server
mcp = MCPServer("Gamma")

# Load API key
folder = Path(__file__).resolve().parent

key = dotenv_values(folder / ".env").get("GAMMA_API_KEY")

url = "https://public-api.gamma.app/v1.0/generations"


# Create PowerPoint presentation
@mcp.tool()
def create_presentation(topic: str, number: int) -> str:
    """Create a PowerPoint presentation using Gamma AI."""

    if not key:
        return "API key not found"

    headers = {
        "X-API-KEY": key.strip()
    }

    data = {
        "inputText": topic,
        "numCards": number,
        "format": "presentation",
        "textMode": "generate",
        "imageOptions": {
            "source": "noImages"
        },
        "exportAs": "pptx"
    }

    # Send request to Gamma
    response = requests.post(
        url, headers=headers, json=data, timeout=45
    )

    response.raise_for_status()

    job = response.json()["generationId"]

    # Wait for presentation generation
    for i in range(60):

        time.sleep(5)

        response = requests.get(
            f"{url}/{job}", headers=headers, timeout=30
        )

        response.raise_for_status()

        result = response.json()

        if result["status"] == "failed":
            return "Presentation generation failed"

        if result["status"] == "completed":

            # Download PowerPoint
            download = requests.get(
                result["exportUrl"], timeout=60
            )

            download.raise_for_status()

            # Save PowerPoint
            output = folder / "output"

            output.mkdir(exist_ok=True)

            path = output / f"slides_{int(time.time())}.pptx"

            path.write_bytes(download.content)

            return str(path)

    return "Still waiting. Check Gamma before retrying."


if __name__ == "__main__":
    mcp.run()