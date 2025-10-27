import logging
import os
from models import FileCreationResult

logger = logging.getLogger("agent")

# Define a fixed save folder (inside your project)
WORKSPACE_DIR = os.path.abspath(os.path.join(os.getcwd(), "."))  # current folder or use another path

def create_file(filename: str, content: str) -> FileCreationResult:
    """
    Creates a file with the given filename and content in the workspace directory.
    Returns a typed FileCreationResult.
    """
    try:
        # Ensure file saves in the workspace
        file_path = os.path.join(WORKSPACE_DIR, filename)

        # Create folders if needed
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        # Write file
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

        logger.info(f"✅ File created successfully at: {file_path}")
        return FileCreationResult(status="ok", filename=file_path)

    except Exception as e:
        logger.exception(f"❌ Error creating file: {filename}")
        return FileCreationResult(status="error", filename=filename, error=str(e))
