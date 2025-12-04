# AI Sticky Notes MCP Server

A simple MCP (Model Context Protocol) server for managing sticky notes.

## Features

- Add notes to a persistent storage file
- Read all stored notes

## Installation

Initialize the project:
```bash
uv init .
```

Add dependencies:
```bash
uv add "mcp[cli]"
```

Install the MCP server:
```bash
uv run mcp install main.py
```

## Usage

Run the server:
```bash
python main.py
```

## Tools

- `add_note(message: str)` - Add a new note
- `read_notes()` - Read all notes

