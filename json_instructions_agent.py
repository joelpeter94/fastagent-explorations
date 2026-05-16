import asyncio
import json
from pathlib import Path

from fast_agent import FastAgent

USAGE_FILE = Path(__file__).parent / "example_usage_help.json"


def build_instructions():
    if not USAGE_FILE.exists():
        return "You are a helpful AI agent."

    spec = json.loads(USAGE_FILE.read_text(encoding="utf-8"))
    nl = "\n"

    required = nl.join(
        f"- {p['name']} ({p['type']}): {p['meaning']}" for p in spec["query_parameters"]["required"]
    )
    optional = nl.join(
        f"- {p['name']} ({p['type']}): {p['meaning']}" for p in spec["query_parameters"]["optional"]
    )

    return f"""{spec['description']}

## Recommended workflow
{nl.join('1. ' + step for step in spec['recommended_workflow'])}

## Important rules
{nl.join('- ' + rule for rule in spec['important_instructions_to_agent'])}

## Common mistakes to avoid
{nl.join('- ' + mistake for mistake in spec['common_mistakes'])}

## Query parameters (required)
{required}

## Query parameters (optional)
{optional}
"""


fast = FastAgent("json-instructions-agent")


@fast.agent(
    instruction=build_instructions(),
    servers=["my-mcp-server", "filesystem"],
)
async def main():
    async with fast.run() as agent:
        await agent.interactive()


if __name__ == "__main__":
    asyncio.run(main())
