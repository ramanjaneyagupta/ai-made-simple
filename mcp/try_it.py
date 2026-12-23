# Talks to server.py the same way an AI app (the "host") does:
# 1. ask what the server offers, 2. call a tool, read a resource, get a prompt.
# Spring Boot picture: this is the Feign client; server.py is the controller.

import asyncio
from pathlib import Path

from fastmcp import Client

SERVER = Path(__file__).parent / "server.py"


async def main():
    async with Client(SERVER) as client:   # starts server.py and connects over stdio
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
        result = await client.call_tool("order_status", {"order_id": "ORD-42"})
        print("Call order_status('ORD-42')   -> " + result.content[0].text)

        contents = await client.read_resource("orders://refund-policy")
        print("Read orders://refund-policy   -> " + contents[0].text)

        message = await client.get_prompt("complaint_reply", {"order_id": "ORD-42"})
        print("Get prompt complaint_reply    -> " + message.messages[0].content.text)


if __name__ == "__main__":
    asyncio.run(main())
