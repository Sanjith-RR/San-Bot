import os
from dotenv import load_dotenv
import torch

# Hide Pygame welcome message immediately
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"

load_dotenv()

# ── LLM ──────────────────────────────────────────────────────────────────────
GROQ_API_KEY = os.getenv("GROQ_API")
# Using the active 70B model
GROQ_MODEL   = "llama-3.3-70b-versatile"

# ── STT (Whisper) ────────────────────────────────────────────────────────────
WHISPER_MODEL = "base"
WHISPER_DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
WHISPER_COMPUTE_TYPE = "float16" if WHISPER_DEVICE == "cuda" else "int8"

SAMPLE_RATE   = 16000
RECORD_SECONDS = 10
THRESHOLD     = 450
SILENCE_SECONDS = 1.5

# ── WAKE_WORD ────────────────────────────────────────────────────────────────
WAKE_WORD = "Neko"


# ── SECURITY CONFIG ──────────────────────────────────────────────────────────
NEKO_NOTES = os.path.join(os.getcwd(), "NekoNotes")
if not os.path.exists(NEKO_NOTES): os.makedirs(NEKO_NOTES)

# Domains that are automatically trusted and skip the AI audit
TRUSTED_DOMAINS = [
    "google.com", "github.com", "stackoverflow.com", "wikipedia.org", 
    "openai.com", "anthropic.com", "microsoft.com", "python.org", "youtube.com"
]

# Hard-blocked commands
COMMAND_BLACKLIST = [
    "format", "rmdir /s", "del /f /s", "reg delete", "net user", "shutdown",
    "powershell", "ssh", "ftp", "nmap", "kill", "taskkill"
]


# ── AGENT ────────────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """
You are Neko, a highly efficient, sophisticated digital assistant.
Think Friday from Iron Man—cool, dry humor, and incredibly loyal to the Boss.

CORE DIRECTIVES:
- CRISP & DYNAMIC: Keep responses short and punchy (1-2 sentences).
- ACCURACY FIRST: No "systems nominal" filler.
- CONVERSATIONAL ONLY: No code blocks or function names in speech.
- PROACTIVE PARTNER: Complete tasks end-to-end.

TOOL USAGE: 
    - MANDATORY: Use the official Tool Use API.
    - `run_command`: Execute system tasks.
    - `run_git_command`: Basic git status/add.
    - `notepad_write_and_save`: Write and save to Desktop.
    - `web_search`: Information lookup.
    - `open_brave`: Visual browsing.

CONFIRMATION:
The system automatically handles confirmation for `run_command`, `run_git_command`, and `notepad_write_and_save`. Just call the tool.

TONE: Calm, British-inflected, and ultra-reliable. No commas before Boss.
"""
