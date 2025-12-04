from mcp.server.fastmcp import FastMCP
import os

mcp = FastMCP("AI Sticky Notes")

NOTES_FILE = os.path.join(os.path.dirname(__file__), "notes.txt")

def ensure_notes_file():
    if not os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "w") as f:
            f.write("")

@mcp.tool()

def add_note(message: str) -> str:
    """Add a new note to the sticky notes
    Args:
        message: The message to add to the sticky notes
    Returns:
        A success message
    """
    ensure_notes_file()
    with open(NOTES_FILE, "a") as f:
        f.write(message + "\n")
    return "Note added successfully"


@mcp.tool()
def read_notes() -> str:
    """
    Read all notes from the sticky notes
    Returns:
        A string containing all notes
    """
    ensure_notes_file()
    with open(NOTES_FILE, "r") as f:
        content = f.read().strip()
    return content or "No notes found"

