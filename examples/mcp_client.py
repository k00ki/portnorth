"""Search PortNorth over MCP and open the first result.

    pip install "mcp>=2,<3"
    python mcp_client.py "extract tables from pdf"
"""
import asyncio
import json
import sys

from mcp import Client

ADDRESS = "https://portnorth.ai/api/v1/mcp?ref=repository"


async def main(problem):
    async with Client(ADDRESS) as client:
        found = await call(client, "search_capabilities", {"query": problem, "limit": 3})
        for entry in found["results"]:
            print(f"{entry['name']}: {entry['description']} [{entry['evidence']['state']}]")
        if found["results"]:
            first = found["results"][0]["id"]
            record = await call(client, "get_capability", {"id": first})
            print(json.dumps(record, indent=2, ensure_ascii=False))


async def call(client, tool, arguments):
    result = await client.call_tool(tool, arguments)
    if result.is_error:
        sys.exit(result.content[0].text)
    return result.structured_content


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit('Usage: python mcp_client.py "the problem to solve, in English"')
    asyncio.run(main(sys.argv[1]))
