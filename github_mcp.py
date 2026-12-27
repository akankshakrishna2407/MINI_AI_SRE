
import os
import asyncio

from dotenv import load_dotenv
from fastmcp import Client
from langchain.mcp import MCPAdapter

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_OWNER = "akankshakrishna2407"
GITHUB_REPO = "MINI_AI_SRE"

MCP_SERVER_URL = "https://api.githubcopilot.com/mcp/"


async def search_github_issues(incident_query):

    if not GITHUB_TOKEN:
        raise ValueError("GITHUB_TOKEN is missing from .env")

    client = Client(
        MCP_SERVER_URL,
        auth=GITHUB_TOKEN
    )

    async with MCPAdapter(client) as adapter:

        tools = await adapter.list_tools()

        issue_tool = next(
            (tool for tool in tools if tool.name == "search_issues"),
            None
        )

        if issue_tool is None:
            raise ValueError("search_issues tool not found")

        result = await issue_tool.ainvoke({
            "owner": GITHUB_OWNER,
            "repo": GITHUB_REPO,
            "query": incident_query,
            "perPage": 5
        })

        return result


# Standalone test
if __name__ == "__main__":

    async def main():
        print("Connecting to GitHub MCP...")

        result = await search_github_issues("incident error failure")

        print("\n========== GITHUB ISSUE RESULTS ==========")
        print(result)

    try:
        asyncio.run(main())

    except Exception as error:
        print("\nGitHub MCP Error:", error)
