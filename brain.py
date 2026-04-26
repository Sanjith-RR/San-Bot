import json
import re
from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL, SYSTEM_PROMPT
from tools import TOOL_DEFINITIONS, TOOL_REGISTRY
from speaker import speak

client = Groq(api_key=GROQ_API_KEY)

# Conversation history (in-memory across turns within a session)
_history: list[dict] = []


def reset_history():
    global _history
    _history = []


# Friendly names for tools to be used in speech
TOOL_VOICE_MAP = {
    "open_application": "Opening application",
    "open_brave": "Activating Brave browser",
    "type_text": "Typing text",
    "web_search": "Searching the web",
    "get_system_info": "Checking system info",
    "take_screenshot": "Taking a screenshot",
    "press_key": "Pressing key",
}

# ... (reset_history and _parse_xml_tool_call remain the same)

def _parse_xml_tool_call(content: str):
    """
    Fallback parser for models that hallucinate <function=name>{"args"} tags.
    """
    match = re.search(r'<function=(\w+)>?\s*(.*?)(?:</function>|>)', content, re.DOTALL)
    if match:
        name = match.group(1)
        args_str = match.group(2).strip()
        
        # If no arguments string at all, return empty dict
        if not args_str:
            return name, {}
            
        try:
            # Clean up common LLM formatting errors in JSON
            args_str = args_str.replace("'", '"')
            args = json.loads(args_str)
        except:
            json_match = re.search(r'(\{.*?\})', args_str, re.DOTALL)
            if json_match:
                try: 
                    args = json.loads(json_match.group(1).replace("'", '"'))
                except: 
                    args = {}
            else:
                args = {}
        
        # Specific fix for web_search missing query
        if name == "web_search" and not args.get("query"):
            args["query"] = "latest news" # Fallback query
            
        return name, args
    return None, None


def think(user_message: str) -> str:
    global _history
    _history.append({"role": "user", "content": user_message})

    for _ in range(5):
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + _history,
            max_tokens=512,
        )

        content = response.choices[0].message.content or ""
        xml_name, xml_args = _parse_xml_tool_call(content)
        
        if xml_name:
            # Provide immediate vocal feedback
            feedback = TOOL_VOICE_MAP.get(xml_name, "Executing tool")
            speak(feedback)
            
            print(f"[Brain] 🔧 Executing: {xml_name}({xml_args})")
            fn = TOOL_REGISTRY.get(xml_name)
            result = fn(**xml_args) if fn else f"Unknown tool: {xml_name}"
            print(f"[Brain] ✅ Result: {result}")
            
            _history.append({"role": "assistant", "content": content})
            _history.append({"role": "user", "content": f"Tool result: {result}"})
            continue 

        # Clean tags from final response
        clean_text = re.sub(r'<function=.*?>.*?(?:</function>|>)', '', content, flags=re.DOTALL).strip()
        _history.append({"role": "assistant", "content": content})
        return clean_text
