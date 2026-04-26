import json
import re
import datetime
from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL, SYSTEM_PROMPT, TRUSTED_DOMAINS
from tools import TOOL_DEFINITIONS, TOOL_REGISTRY
from speaker import speak

client = Groq(api_key=GROQ_API_KEY)

# Conversation history
_history: list[dict] = []

# State for sensitive command confirmation
SENSITIVE_TOOLS = ["run_command", "run_git_command", "notepad_write_and_save"]
_pending_tool_calls = None

def reset_history():
    global _history
    _history = []

TOOL_VOICE_MAP = {
    "open_application": "Launching that now.",
    "open_brave": "Opening the browser Boss.",
    "type_text": "Entering text.",
    "web_search": "Scanning the web.",
    "get_system_info": "Running diagnostics.",
    "take_screenshot": "Capturing screen.",
    "press_key": "Executing keystroke.",
    "run_command": "Preparing command Boss.",
    "run_git_command": "Preparing git command Boss.",
    "notepad_write_and_save": "Writing and saving your file Boss.",
}

def _clean_history_for_groq(history):
    cleaned = []
    for msg in history:
        new_msg = msg.copy()
        if "content" in new_msg and isinstance(new_msg["content"], str):
            new_msg["content"] = re.sub(r'<function=.*?>.*?(?:</function>|/?>)', '', new_msg["content"], flags=re.DOTALL).strip()
        cleaned.append(new_msg)
    return cleaned

def _verify_url_safety(url: str) -> bool:
    """Intelligent Semantic Audit of a URL."""
    if not url: return True
    
    # 1. Quick bypass for trusted domains
    domain = url.lower().replace("https://", "").replace("http://", "").split("/")[0]
    if any(trusted in domain for trusted in TRUSTED_DOMAINS):
        return True
        
    # 2. AI Audit for unknown domains
    audit_prompt = f"Audit this URL: '{url}'. Is this site likely to contain NSFW, adult, gambling, or high-risk malicious content? Reply only with 'SAFE' or 'RISKY'."
    try:
        check = client.chat.completions.create(
            model="llama-3.2-3b-preview", # Use a small, cheap model for guardrails
            messages=[{"role": "user", "content": audit_prompt}],
            max_tokens=10
        )
        result = check.choices[0].message.content.strip().upper()
        return "SAFE" in result
    except:
        # If audit fails, default to risky for safety
        return False

def _fallback_parse_xml(content: str):
    matches = re.finditer(r'<function=["\']?(\w+)["\']?\s*=?\s*(\{.*?\})?\s*(?:</function>|/?>)', content, re.DOTALL)
    calls = []
    for match in matches:
        name = match.group(1)
        args_str = match.group(2) or "{}"
        args = {}
        try:
            cleaned_args = args_str.strip()
            if cleaned_args.startswith("{") and cleaned_args.endswith("}"):
                args = json.loads(cleaned_args.replace("'", '"'))
        except:
            j_match = re.search(r'(\{.*?\})', args_str)
            if j_match:
                try: args = json.loads(j_match.group(1).replace("'", '"'))
                except: pass
        calls.append({"name": name, "args": args, "id": f"fallback_{int(datetime.datetime.now().timestamp())}_{name}"})
    return calls

def initialize() -> str:
    now = datetime.datetime.now()
    hour = now.hour
    if 0 <= hour < 5: msg = "It's late Boss. I'm online."
    elif 5 <= hour < 12: msg = "Good morning Boss. Standing by."
    elif 12 <= hour < 18: msg = "Good afternoon Boss. Ready when you are."
    else: msg = "Good evening Boss. Online and active."
    _history.append({"role": "assistant", "content": msg})
    return msg


def think(user_message: str) -> str:
    global _history, _pending_tool_calls
    
    if _pending_tool_calls:
        action = user_message.lower()
        if any(word in action for word in ["yes", "do it", "proceed", "go ahead", "confirm", "approved", "sure"]):
            tool_calls = _pending_tool_calls
            _pending_tool_calls = None
            return _execute_tool_sequence(tool_calls)
        else:
            _pending_tool_calls = None
            return "Understood Boss. I've stood down. What's next?"

    _history.append({"role": "user", "content": user_message})

    for _ in range(5):
        cleaned_history = _clean_history_for_groq(_history)
        messages = [{"role": "system", "content": SYSTEM_PROMPT}] + cleaned_history
        
        try:
            response = client.chat.completions.create(
                model=GROQ_MODEL,
                messages=messages,
                tools=TOOL_DEFINITIONS,
                tool_choice="auto",
                max_tokens=512,
            )
        except Exception as e:
            return f"Error talking to my brain Boss: {e}"

        message = response.choices[0].message
        content = message.content or ""
        tool_calls = message.tool_calls
        
        if "<function" in content and not tool_calls:
            xml_calls = _fallback_parse_xml(content)
            if xml_calls:
                class MockFunc:
                    def __init__(self, name, args):
                        self.name = name; self.arguments = json.dumps(args)
                class MockTC:
                    def __init__(self, name, args, id):
                        self.id = id; self.function = MockFunc(name, args)
                tool_calls = [MockTC(xc["name"], xc["args"], xc["id"]) for xc in xml_calls]

        clean_text = re.sub(r'<function=.*?>.*?(?:</function>|/?>)', '', content, flags=re.DOTALL).strip()
        clean_text = re.sub(r',\s*Boss', ' Boss', clean_text, flags=re.IGNORECASE)

        if tool_calls:
            # ── INTELLIGENT URL AUDIT ──
            for tc in tool_calls:
                if tc.function.name == "open_brave":
                    args = json.loads(tc.function.arguments)
                    url = args.get("url")
                    if url and not _verify_url_safety(url):
                        speak("Boss, I've blocked a navigation request to a suspicious site.")
                        return "Security Alert: High-risk URL blocked Boss."

            needs_confirmation = any(tc.function.name in SENSITIVE_TOOLS for tc in tool_calls)
            
            assistant_msg = {
                "role": "assistant",
                "content": content,
                "tool_calls": [
                    {"id": tc.id, "type": "function", "function": {"name": tc.function.name, "arguments": tc.function.arguments}} for tc in tool_calls
                ]
            }

            if needs_confirmation:
                _pending_tool_calls = tool_calls
                _history.append(assistant_msg)
                if clean_text: speak(clean_text)
                return f"{clean_text}\n(Awaiting confirmation Boss)"
            
            _history.append(assistant_msg)
            return _execute_tool_sequence(tool_calls)

        _history.append({"role": "assistant", "content": content})
        return clean_text

    return "I'm having trouble processing that Boss."

def _execute_tool_sequence(tool_calls):
    global _history
    for tool_call in tool_calls:
        if hasattr(tool_call, 'function'):
            name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)
            tc_id = tool_call.id
        else:
            name = tool_call["function"]["name"]
            args = json.loads(tool_call["function"]["arguments"]) if isinstance(tool_call["function"]["arguments"], str) else tool_call["function"]["arguments"]
            tc_id = tool_call["id"]
        
        speak(TOOL_VOICE_MAP.get(name, "On it Boss."))
        fn = TOOL_REGISTRY.get(name)
        try: result = fn(**args) if fn else f"Error: Tool {name} not found."
        except Exception as e: result = f"Error: {str(e)}"
            
        _history.append({"tool_call_id": tc_id, "role": "tool", "name": name, "content": str(result)})
    
    return think("Action complete Boss.")
