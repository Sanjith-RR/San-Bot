from tools.os_control  import open_application, open_brave, type_text, press_key, take_screenshot, run_command, run_git_command, notepad_write_and_save
from tools.web_search  import web_search
from tools.system_info import get_system_info

# ── Tool registry ─────────────────────────────────────────────────────────────
TOOL_REGISTRY = {
    "open_application": open_application,
    "open_brave":       open_brave,
    "type_text":        type_text,
    "press_key":        press_key,
    "take_screenshot":  take_screenshot,
    "run_command":      run_command,
    "run_git_command":  run_git_command,
    "notepad_write_and_save": notepad_write_and_save,
    "web_search":       web_search,
    "get_system_info":  get_system_info,
}

# ── Groq-style tool definitions ──────────────────────────────────────────────
TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "open_application",
            "description": "Open a Windows application by name.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "App name or executable"}
                },
                "required": ["name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "run_command",
            "description": "Execute a shell command (CMD/PowerShell) and get the output.",
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {"type": "string", "description": "The command to run"}
                },
                "required": ["command"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "run_git_command",
            "description": "Basic git status or add_all.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["status", "add_all"]}
                },
                "required": ["action"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "notepad_write_and_save",
            "description": "Write content to Notepad and save it to Desktop.",
            "parameters": {
                "type": "object",
                "properties": {
                    "content": {"type": "string", "description": "Text to write"},
                    "filename": {"type": "string", "description": "Filename"}
                },
                "required": ["content", "filename"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "open_brave",
            "description": "Open the Brave browser.",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {"type": "string", "description": "Optional URL"}
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "type_text",
            "description": "Type text.",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {"type": "string", "description": "Text to type"}
                },
                "required": ["text"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "press_key",
            "description": "Press a key.",
            "parameters": {
                "type": "object",
                "properties": {
                    "key": {"type": "string", "description": "Key"}
                },
                "required": ["key"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "take_screenshot",
            "description": "Take a screenshot.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the web.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Query"}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_system_info",
            "description": "Get system info.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]
