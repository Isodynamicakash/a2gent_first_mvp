from typing import List, Dict, Any

_memory: List[Dict[str, Any]] = []

def append_memory(role: str, message: str, meta: Dict[str, Any] = None) -> Dict[str, Any]:
    entry = {"role": role, "message": message, "meta": meta or {}}
    _memory.append(entry)
    return entry

def read_memory() -> List[Dict[str, Any]]:
    return list(_memory)

def clear_memory() -> None:
    _memory.clear()
