import asyncio
from pathlib import Path

from fast_agent import FastAgent

INSTRUCTIONS_FILE = Path(__file__).parent / "instructions.example.md"
EXTRA_DISPLAY_RULES = """
Additional display rules:
- Acknowledge the user's query before doing anything else.
- Break the work into clear steps.
- Name the tools you call and why.
- Present results with headings and tables when it helps readability.
"""


def load_instructions():
    base = INSTRUCTIONS_FILE.read_text(encoding="utf-8") if INSTRUCTIONS_FILE.exists() else "You are a helpful AI agent."
    return base + "\n" + EXTRA_DISPLAY_RULES


def step(label, detail=""):
    print(f"\n>>> {label}")
    if detail:
        print(f"    {detail}")


fast = FastAgent("logged-agent")


@fast.agent(
    instruction=load_instructions(),
    servers=["my-mcp-server", "filesystem"],
)
async def main():
    step("Starting agent", "Connecting to MCP servers")
    async with fast.run() as agent:
        step("Ready", "Type a question or :exit to quit")
        await agent.interactive()


if __name__ == "__main__":
    asyncio.run(main())
