import os
import asyncio
import logging
import json
import re
from dotenv import load_dotenv
from memory import append_memory, read_memory, clear_memory
from tools import get_tool_by_name
from prompt_template import build_prompt
from log import setup_logger
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
logger = setup_logger(level=os.environ.get("LOG_LEVEL", "INFO"))

GEM_API_KEY = os.environ.get("GOOGLE_API_KEY")

# Initialize LLMs
flash_llm = ChatGoogleGenerativeAI(
    model="gemini-flash-latest", temperature=0, google_api_key=GEM_API_KEY
)
pro_llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-pro", temperature=0, google_api_key=GEM_API_KEY
)

MAX_STEPS = 6  # Prevent infinite loops


async def call_tool(tool_name: str, params: dict):
    """Call a tool asynchronously and return typed result"""
    tool_func = get_tool_by_name(tool_name)
    if not tool_func:
        logger.error(f"Tool {tool_name} not found")
        return {"error": f"Tool {tool_name} not found"}

    try:
        if asyncio.iscoroutinefunction(tool_func):
            result = await tool_func(**params)
        else:
            result = await asyncio.to_thread(lambda: tool_func(**params))
        logger.info(f"Tool {tool_name} executed successfully: {result}")
        return result
    except Exception as e:
        logger.exception(f"Error executing tool {tool_name}")
        return {"error": str(e)}


def parse_tool_calls(llm_content: str):
    """
    Parse LLM output into Thought -> Action -> ActionInput
    Expects format: Thought -> Action -> ActionInput
    """
    pattern = re.compile(
        r"Thought:\s*(?P<thought>.*?)\nAction:\s*(?P<action>\w+)\nActionInput:\s*(?P<params>\{.*?\})",
        re.DOTALL,
    )
    matches = pattern.finditer(llm_content)
    steps = []
    for m in matches:
        thought = m.group("thought").strip()
        action = m.group("action").strip()
        try:
            params = json.loads(m.group("params").strip())
        except json.JSONDecodeError:
            params = {}
        steps.append({"thought": thought, "action": action, "params": params})
    return steps


async def run_agent(task: str, model_type="flash"):
    """Run full REACT loop for the task"""
    clear_memory()
    append_memory("system", "Agent started")
    append_memory("user", task)

    # Select LLM
    llm = flash_llm if model_type == "flash" else pro_llm
    prompt = build_prompt(task)
    append_memory("assistant", prompt)
    logger.info(f"Prompt sent to LLM: {prompt[:500]}...")

    # Simplified LLM invocation (no HumanMessage)
    ai_response = llm.invoke(prompt)
    content = ai_response.content
    
    # ✅ FIX: Convert list responses into a proper string
    if isinstance(content, list):
        content = "\n".join(content)

    append_memory("assistant", content)
    logger.info(f"LLM Response: {content[:500]}...")

    # Parse LLM steps
    steps = parse_tool_calls(content)
    step_count = 0
    final_answer = None

    for step in steps:
        if step_count >= MAX_STEPS:
            logger.warning("Max steps reached, stopping execution")
            break

        thought = step["thought"]
        action = step["action"]
        params = step["params"]

        append_memory("assistant", f"Thought: {thought}")
        append_memory("assistant", f"Action: {action}, Params: {params}")

        # Call the tool
        result = await call_tool(action, params)
        append_memory("tool", str(result))
        logger.info(f"Observation: {result}")

        step_count += 1

    # If LLM provides final answer in the last lines, extract it
    final_match = re.search(r"Final Answer:\s*(.*)", content, re.DOTALL)
    if final_match:
        final_answer = final_match.group(1).strip()
    else:
        final_answer = "No explicit final answer provided by LLM."

    append_memory("assistant", f"Final Answer: {final_answer}")
    return final_answer, read_memory()
