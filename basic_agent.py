import asyncio

from fast_agent import FastAgent

fast = FastAgent("basic-agent")


@fast.agent(instruction="You are a helpful AI agent.")
async def main():
    async with fast.run() as agent:
        await agent.interactive()


if __name__ == "__main__":
    asyncio.run(main())
