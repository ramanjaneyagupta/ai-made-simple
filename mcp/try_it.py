# Talks to an MCP server the same way an AI app (the "host") does:
# 1. ask what the server offers, 2. call a tool, read a resource, get a prompt.
# Spring Boot picture: this is the RestTemplate; the server is the controller.
#
#   python try_it.py        -> talks to server.py (Python)
#   python try_it.py java   -> talks to java/target/orders-mcp-1.0.jar (Java)
#
# Same client, two servers: that's the point of a standard (like JDBC).

import asyncio
import sys
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport

HERE = Path(__file__).parent


async def main():
    if len(sys.argv) > 1 and sys.argv[1] == "java":
        server = StdioTransport(command="java", args=["-jar", str(HERE / "java/target/orders-mcp-1.0.jar")])
        id_name = "orderId"      # Java parameter name
    else:
        server = HERE / "server.py"
        id_name = "order_id"     # Python parameter name

    async with Client(server) as client:   # starts the server and connects over stdio
        print("Tools:")
        for tool in await client.list_tools():
            print("  " + tool.name + " - " + tool.description)

        print("Resources:")
        for resource in await client.list_resources():
            print("  " + str(resource.uri))

        print("Prompts:")
        for prompt in await client.list_prompts():
            print("  " + prompt.name)

        print()
        result = await client.call_tool("order_status", {id_name: "ORD-42"})
        print("Call order_status('ORD-42')   -> " + result.content[0].text)

        contents = await client.read_resource("orders://refund-policy")
        print("Read orders://refund-policy   -> " + contents[0].text)

        message = await client.get_prompt("complaint_reply", {"order_id": "ORD-42"})
        print("Get prompt complaint_reply    -> " + message.messages[0].content.text)


if __name__ == "__main__":
    asyncio.run(main())
