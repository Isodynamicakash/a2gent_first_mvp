import subprocess
import logging
from models import CodeExecutionResult

logger = logging.getLogger("agent")

def code_executor(code: str, timeout: int = 30) -> CodeExecutionResult:
    """
    Execute Python code as a subprocess.
    Returns a typed CodeExecutionResult with stdout, stderr, returncode, or error.
    """
    try:
        result = subprocess.run(
            ["python", "-c", code],
            capture_output=True,
            text=True,
            timeout=timeout
        )
        return CodeExecutionResult(
            stdout=result.stdout,
            stderr=result.stderr,
            returncode=result.returncode
        )

    except subprocess.TimeoutExpired:
        logger.exception("Code execution timed out")
        return CodeExecutionResult(error=f"Code execution timed out after {timeout} seconds")

    except Exception as e:
        logger.exception("Error executing code")
        return CodeExecutionResult(error=str(e))
