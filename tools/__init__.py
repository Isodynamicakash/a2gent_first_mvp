from .web_search_and_fetch import web_search_and_fetch
from .code_executer import code_executor
from .create_file import create_file
from .url_fetch_content import url_fetch_content

TOOLS = [web_search_and_fetch, code_executor, create_file, url_fetch_content]
_tool_map = {t.__name__: t for t in TOOLS}

def get_tool_by_name(name: str):
    return _tool_map.get(name)
