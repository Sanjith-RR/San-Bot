# Neko — Phase 1 Local Agentic AI

## Setup (Windows)

### 1. Install Python dependencies
```bash
pip install groq faster-whisper pyaudio edge-tts pyautogui duckduckgo-search psutil
```

If `pyaudio` fails on Windows:
```bash
pip install pipwin
pipwin install pyaudio
```

### 2. Set your Groq API key
Get a free key at https://console.groq.com

Option A — environment variable (recommended):
```powershell
$env:GROQ_API_KEY = "gsk_your_key_here"
```

Option B — edit `config.py` directly and paste your key.

### 3. Run

**Voice mode** (full — mic required):
```bash
python main.py
```

**Text mode** (great for testing, no mic needed):
```bash
python main.py --text
```

---

## How it works

```
[Mic] → Wake word "Neko" detected
      → Records 6s of audio
      → Whisper transcribes it locally
      → Groq LLM decides: answer or use tool?
      → Tool executes (open app / search / etc.)
      → LLM composes reply
      → edge-tts speaks it back
```

---

## Adding new tools

1. Create a function in `tools/` directory
2. Add it to `TOOL_REGISTRY` in `tools/__init__.py`
3. Add a tool definition to `TOOL_DEFINITIONS` in `tools/__init__.py`
4. The LLM will automatically use it when relevant

---

## Example commands

- "Neko, open Chrome"
- "Neko, what time is it?"
- "Neko, search for the latest news on ESP32"
- "Neko, take a screenshot"
- "Neko, type hello world"
- "Neko, what's my battery level?"
- "Neko, open VS Code"

---

## Phase 2 preview
Once this is working, Phase 2 will add:
- `tools/esp32_control.py` — send commands to your RC car over Wi-Fi
- A React Native / Flutter mobile UI that talks to Neko via a local API server
- Computer vision integration (Phase 3)
