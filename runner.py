import asyncio
from agent_orchestrator import run_agent
from tasks import tasks

async def main():
    for task in tasks:
        print("\n" + "="*100)
        print(f"Running Flash model for task:\n{task}\n")
        final_answer, memory = await run_agent(task, model_type="flash")
        print("Flash Final Answer:\n", final_answer)
        print("\nMemory entries:")
        for entry in memory:
            print(entry)
        
        print("\n" + "-"*100)
        print(f"Running Pro model for task:\n{task}\n")
        final_answer, memory = await run_agent(task, model_type="pro")
        print("Pro Final Answer:\n", final_answer)
        print("\nMemory entries:")
        for entry in memory:
            print(entry)
        print("\n" + "="*100 + "\n")

if __name__ == "__main__":
    asyncio.run(main())
