from langchain_mcp_adapters.client import MultiServerMCPClient

from langchain.agents import create_agent

import asyncio

import os

from dotenv import load_dotenv

# Load environment variables from .env file

load_dotenv("C:\\Users\\Admin\\Desktop\\langchain\\.env")

async def main():

    # Create a MultiServerMCPClient with the Database Server

    client = MultiServerMCPClient(

        {

            "database": {

                "transport": "stdio",  # Local subprocess communication

                "command": "python",

                "args": ["C:\\Users\\Admin\\Desktop\\langchain\\03-DatabaseServer.py"],

            }

        }

    )

    # Get tools from the MCP server

    tools = await client.get_tools()

    print(f"Available tools: {[tool.name for tool in tools]}")

    # Create a LangChain agent using create_agent with gpt-4o-mini

    agent = create_agent(

        "openai:gpt-4o-mini",  # Model specification

        tools  # MCP tools

    )

    # Example query: list all tables

    print("\n" + "="*80)

    print("List all tables in the fintech database")

    print("="*80)

    result = await agent.ainvoke({

        "messages": [{"role": "user", "content": "List all tables in the database located at C:\\Users\\Admin\\Desktop\\langchain\\fintech.db"}]

    })

    print(f"\nResult: {result['messages'][-1].content}\n")

    # No explicit client.close() needed — MultiServerMCPClient handles cleanup

if __name__ == "__main__":

    asyncio.run(main())
 