# 📝 AI Sticky Notes MCP Server

> A simple MCP (Model Context Protocol) server for managing sticky notes with persistent storage.

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![MCP](https://img.shields.io/badge/MCP-1.23.1-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## ✨ Features

- 📌 **Add Notes** - Store notes in a persistent file
- 📖 **Read Notes** - Retrieve all stored notes
- 🔄 **Persistent Storage** - Notes are saved automatically
- 🚀 **FastMCP** - Built with FastMCP for easy integration

---

## 🛠️ Installation

### Step 1: Initialize the project
```bash
uv init .
```

### Step 2: Add dependencies
```bash
uv add "mcp[cli]"
```

### Step 3: Install the MCP server
```bash
uv run mcp install main.py
```

---

## 🚀 Usage

Run the server:
```bash
python main.py
```

Or using uv:
```bash
uv run python main.py
```

---

## 🔧 Available Tools

| Tool | Description | Parameters |
|------|-------------|------------|
| `add_note` | Add a new note to the sticky notes | `message: str` |
| `read_notes` | Read all notes from the sticky notes | None |

### Example Usage

```python
# Add a note
add_note("Remember to buy groceries")

# Read all notes
read_notes()
```

---

## 📁 Project Structure

```
mcp-server-project/
├── main.py          # Main server file
├── notes.txt        # Notes storage file (auto-created)
├── pyproject.toml   # Project configuration
└── README.md        # This file
```

---

## 📚 Requirements

- Python 3.12+
- `mcp[cli]>=1.23.1`

---

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

---

## 📄 License

MIT License
