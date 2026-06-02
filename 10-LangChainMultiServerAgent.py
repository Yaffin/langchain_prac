from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
import asyncio
import os

# Ensure you have OPENAI_API_KEY set in your environment
# os.environ["OPENAI_API_KEY"] = "your-api-key-here"


async def main():
    # Create a MultiServerMCPClient with both FileSystem and Database servers
    client = MultiServerMCPClient(
        {
            "filesystem": {
                "transport": "stdio",  # Local subprocess communication
                "command": "python",
                # Update with the absolute path to your FileSystemServer script
                "args": ["C:\\path\\to\\your\\workspace\\01-FileSystemServer.py"],
            },
            "database": {
                "transport": "http",  # Streamable HTTP transport
                # Make sure DatabaseServerStreamableHTTP is running on port 8000
                "url": "http://localhost:8000/mcp",
            }
        }
    )

    # Get tools from all MCP servers
    tools = await client.get_tools()
    print(f"Available tools: {[tool.name for tool in tools]}")

    # Create a LangChain agent using create_agent with gpt-4o-mini
    agent = create_agent(
        "openai:gpt-4o-mini",  # Model specification
        tools  # Combined MCP tools from multiple servers
    )

    # Example: Query database and save results to a file
    print("\n" + "="*80)
    print("Multi-Server Task: Query database and save results to file")
    print("="*80)
    result = await agent.ainvoke({
        "messages": [{"role": "user", "content": """First, get the first 5 customers from the customers table in c:\\database\\fintech.db.
        Then, write these results to a file named c:\\database\\top5_customers.txt.
        Finally, read and show me the contents of the file."""}]
    })
    print(f"\nResult: {result['messages'][-1].content}\n")

    # Example: List files in a directory
    print("\n" + "="*80)
    print("File System Task: List files in database directory")
    print("="*80)
    result = await agent.ainvoke({
        "messages": [{"role": "user", "content": "List all files in the c:\\database directory"}]
    })
    print(f"\nResult: {result['messages'][-1].content}\n")

    # Close the client
    await client.close()


if __name__ == "__main__":
    asyncio.run(main())