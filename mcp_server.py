from pathlib import Path
from typing import Any, Dict, List
from mcp.server import Server
import mcp.types as types
from mcp.server.stdio import stdio_server

import rules as rulebook

# BuildRight: MCP Server for Claude Desktop
# Provides real-time engineering health checks by querying the FastMemory ontological graph.

# Absolute, because MCP clients start servers from their own working directory.
RULES = rulebook.load_rules(Path(__file__).resolve().parent / "buildright.md")

server = Server("buildright")

@server.list_tools()
async def handle_list_tools() -> List[types.Tool]:
    """List available engineering health tools."""
    return [
        types.Tool(
            name="get_standards_overview",
            description="Get a high-level overview of the engineering standards currently loaded in BuildRight.",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        types.Tool(
            name="query_engineering_rule",
            description="Query the specific logic, data connections, and access controls for a coding principle.",
            inputSchema={
                "type": "object",
                "properties": {
                    "rule_id": {
                        "type": "string",
                        "description": "The unique ID of the rule to query (e.g., OWASP_A01, SOLID_SRP).",
                    }
                },
                "required": ["rule_id"],
            },
        ),
        types.Tool(
            name="search_best_practices",
            description="Search for engineering best practices by keyword (e.g., 'injection', 'decoupling').",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The keyword or topic to search for in the ontological memory.",
                    }
                },
                "required": ["query"],
            },
        )
    ]

def describe(rule: Dict[str, str]) -> str:
    return (
        f"### [RULE: {rule['id']}]\n"
        f"**Category**: {rule['category']}\n"
        f"**Action**: {rule.get('action', '')}\n"
        f"**Logic**: {rule.get('logic', '')}\n"
        f"**Data Connections**: {rule.get('data_connections', '')}\n"
        f"**Access**: {rule.get('access', '')}\n"
        f"**Events**: {rule.get('events', '')}"
    )

@server.call_tool()
async def handle_call_tool(
    name: str, arguments: Dict[str, Any] | None
) -> List[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    """Handle tool execution requests."""
    if not arguments:
        arguments = {}

    if name == "get_standards_overview":
        return [types.TextContent(type="text", text=f"BuildRight has {len(RULES)} rules:\n{rulebook.overview(RULES)}")]

    elif name == "query_engineering_rule":
        rule_id = arguments.get("rule_id", "")
        matches = rulebook.find_by_id(RULES, rule_id)
        if not matches:
            return [types.TextContent(type="text", text=f"Error: Rule ID '{rule_id}' was not found. Use search_best_practices to look for it by keyword.")]
        return [types.TextContent(type="text", text="\n\n".join(describe(r) for r in matches))]

    elif name == "search_best_practices":
        query = arguments.get("query", "")
        matches = rulebook.search(RULES, query)
        if not matches:
            return [types.TextContent(type="text", text=f"No rules found for '{query}'.")]
        listed = "\n".join(f"- {r['id']}: {r.get('logic', '')}" for r in matches)
        return [types.TextContent(type="text", text=f"{len(matches)} rules found:\n{listed}")]

    else:
        raise ValueError(f"Unknown tool: {name}")

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options(),
        )

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
