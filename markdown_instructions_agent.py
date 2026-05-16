import asyncio
from pathlib import Path

from fast_agent import FastAgent

INSTRUCTIONS_FILE = Path(__file__).parent / "instructions.example.md"
FALLBACK_INSTRUCTION = "You are a helpful AI agent."


def load_instructions():
    if INSTRUCTIONS_FILE.exists():
        return INSTRUCTIONS_FILE.read_text(encoding="utf-8")
    return FALLBACK_INSTRUCTION


fast = FastAgent("markdown-instructions-agent")


@fast.agent(
    instruction=load_instructions(),
    servers=["my-mcp-server", "filesystem"],
)
async def main():
    async with fast.run() as agent:
        await agent.interactive()


if __name__ == "__main__":
    asyncio.run(main())
