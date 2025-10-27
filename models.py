from pydantic import BaseModel, HttpUrl
from typing import Optional, List, Dict, Any

# ---------------- Web Search Tool ----------------
class WebSearchResult(BaseModel):
    url: HttpUrl
    title: Optional[str] = None
    snippet: Optional[str] = None
    rank: Optional[int] = None
    source: Optional[str] = None
    fetch_status: Optional[int] = None
    fetch_time_s: Optional[float] = None
    error: Optional[str] = None

# ---------------- Code Executor Tool ----------------
class CodeExecutionResult(BaseModel):
    stdout: Optional[str] = None
    stderr: Optional[str] = None
    returncode: Optional[int] = None
    error: Optional[str] = None

# ---------------- Create File Tool ----------------
class FileCreationResult(BaseModel):
    status: str
    filename: Optional[str] = None
    error: Optional[str] = None

# ---------------- URL Fetch Tool ----------------
class UrlFetchResult(BaseModel):
    url: HttpUrl
    text: Optional[str] = None
    fetch_status: Optional[int] = None
    fetch_time_s: Optional[float] = None
    error: Optional[str] = None

# ---------------- Memory Entry ----------------
class MemoryEntry(BaseModel):
    role: str  # "system", "user", "assistant", "tool"
    message: str
    meta: Optional[Dict[str, Any]] = None
