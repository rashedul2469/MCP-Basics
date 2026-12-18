import asyncio
import sys
from mcp import Client, StdioServerParameters

server_a = StdioServerParameters(
    command=sys.executable,
    args=["basic_struct_mcp_server.py","Calculator"]
)

server_b = StdioServerParameters(
    command=sys.executable,
    args=["basic_struct_mcp_server.py","Text Server"]
)

async def main():
    async with Client(server_a) as client1,Client(server_b) as client2:
        a = 20
        b = 5
        text = "Hello World"

        result1 = await client1.call_tool(
            "add", {"a": a, "b": b}
        )

        result2 = await client1.call_tool(
            "subtract", {"a": a, "b": b}
        )

        result3 = await client1.call_tool(
            "multiply", {"a": a, "b": b}
        )



        result4 = await client2.call_tool(
            "uppercase", {"text": text}
        )

        result5 = await client2.call_tool(
            "lowercase", {"text": text}
        )

        result6 = await client2.call_tool(
            "reverse_text", {"text": text}
        )

        result7 = await client2.call_tool(
            "count_characters", {"text": text}
        )

        result8 = await client2.call_tool(
            "count_words", {"text": text}
        )


        print("Addition:", result1.structured_content["result"])
        print("Subtraction:", result2.structured_content["result"])
        print("Multiplication:", result3.structured_content["result"])

        print("Uppercase:", result4.structured_content["result"])
        print("Lowercase:", result5.structured_content["result"])
        print("Reversed:", result6.structured_content["result"])
        print("Characters:", result7.structured_content["result"])
        print("Words:", result8.structured_content["result"])


asyncio.run(main())
