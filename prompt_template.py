from langchain_core.prompts import ChatPromptTemplate

TOOLS_DOC = """
Available Tools:

1. web_search_and_fetch
   - Purpose: Search web or fetch content from URLs.
   - Parameters:
       - query_or_url (str)
       - num_results (int, optional, default=5)
   - Returns: List[WebSearchResult]

2. code_executor
   - Purpose: Execute Python code.
   - Parameters:
       - code (str)
       - timeout (int, optional, default=30)
   - Returns: CodeExecutionResult

3. create_file
   - Purpose: Create a file with content.
   - Parameters:
       - filename (str)
       - content (str)
   - Returns: FileCreationResult

4. url_fetch_content
   - Purpose: Fetch text from a URL.
   - Parameters:
       - url (str)
       - max_chars (int, optional, default=4000)
   - Returns: UrlFetchResult
"""

FEW_SHOT_EXAMPLES = """
Example 1: Save a generated poem

Thought: I should generate a short poem and save it to a file.
Action: code_executor
ActionInput: {"code": "poem='Roses are red\\nAI is blue'\\nprint(poem)"}
Observation: {"stdout":"Roses are red\\nAI is blue"}

Thought: Now I save the poem to a file.
Action: create_file
ActionInput: {"filename":"ai_poem.txt","content":"Roses are red\\nAI is blue"}
Observation: {"status":"ok","filename":"ai_poem.txt"}

Final Answer: The poem has been saved in ai_poem.txt
"""

SYSTEM_INSTRUCTIONS = """
You are a precise REACT agent.
- Think carefully before taking Action.
- Only use tools when necessary.
- Pass parameters exactly as documented.
- Record Observation after tool execution and use it for next Thought.
- Only output Final Answer after all steps.
- Memory contains past tool outputs.
- Follow format exactly: Thought -> Action -> ActionInput -> Observation -> (repeat)
"""

PROMPT_TEMPLATE = ChatPromptTemplate.from_template(
    "{system_instructions}\n\n{tools_doc}\n\n{few_shot_examples}\n\nUser Request: {user_request}"
)

def build_prompt(user_request: str) -> str:
    """
    Returns the fully formatted prompt as a string,
    ready to be wrapped in HumanMessage for Gemini LLM.
    """
    return PROMPT_TEMPLATE.format(
        system_instructions=SYSTEM_INSTRUCTIONS,
        tools_doc=TOOLS_DOC,
        few_shot_examples=FEW_SHOT_EXAMPLES,
        user_request=user_request
    )
