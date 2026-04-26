from tools.os_control  import open_application, open_brave, type_text, press_key, take_screenshot
from tools.web_search  import web_search
from tools.system_info import get_system_info

# ── Tool registry ─────────────────────────────────────────────────────────────
# Each entry maps the function name (as the LLM will call it) to the actual fn.
TOOL_REGISTRY = {
    "open_application": open_application,
    "open_brave":       open_brave,
    "type_text":        type_text,
    "press_key":        press_key,
    "take_screenshot":  take_screenshot,
    "web_search":       web_search,
    "get_system_info":  get_system_info,
}

# ── Groq-style tool definitions (passed to the API) ──────────────────────────
TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "open_application",
            "description": "Open a Windows application by name (e.g. notepad, spotify, vscode, calculator).",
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
            "name": "open_brave",
            "description": "Open the Brave browser, optionally to a specific URL.",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {"type": "string", "description": "Optional URL to open (e.g. google.com)"}
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "type_text",
            "description": "Type text at the current cursor position.",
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
            "description": "Press a keyboard key or shortcut (e.g. 'enter', 'ctrl+c', 'alt+tab').",
            "parameters": {
                "type": "object",
                "properties": {
                    "key": {"type": "string", "description": "Key or combo string"}
                },
                "required": ["key"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "take_screenshot",
            "description": "Take a screenshot and save it to the Desktop.",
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
            "description": "Search the web using DuckDuckGo and return top results.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_system_info",
            "description": "Get current time, date, battery level, CPU and RAM usage.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]
