import subprocess
import pyautogui
import os
import datetime
from config import ALLOWED_PATHS, COMMAND_BLACKLIST, URL_BLACKLIST, NEKO_NOTES

# Map friendly names → Windows executables
APP_MAP = {
    "brave":       "brave",
    "browser":     "brave",
    "notepad":     "notepad",
    "calculator":  "calc",
    "vscode":      "code",
    "explorer":    "explorer",
}

def _security_check(command: str) -> bool:
    cmd_lower = command.lower()
    for forbidden in COMMAND_BLACKLIST:
        if forbidden in cmd_lower:
            return False
    return True

def _path_check(path: str) -> bool:
    """Hard-line path check. Only allowed within NEKO_NOTES."""
    abs_path = os.path.abspath(path)
    allowed_abs = os.path.abspath(NEKO_NOTES)
    return abs_path.startswith(allowed_abs)

def _url_check(url: str) -> bool:
    """Prevent navigation to sensitive/hallucinated content."""
    if not url: return True
    url_lower = url.lower()
    for word in URL_BLACKLIST:
        if word in url_lower:
            return False
    return True

def open_application(name: str) -> str:
    key = name.lower().strip()
    exe = APP_MAP.get(key, key)
    # Prevent opening shells
    if any(x in exe for x in ["powershell", "cmd", "terminal", "wt"]):
        return "Security block: Shell access denied Boss."
    try:
        subprocess.Popen(exe, shell=True)
        return f"Opened {name} Boss."
    except Exception as e:
        return f"Failed to open {name}: {e}"


def run_command(command: str) -> str:
    if not _security_check(command):
        return "SECURITY ALERT: Command blacklisted Boss."
    
    # Force context into NEKO_NOTES if possible
    try:
        output = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT, text=True, cwd=NEKO_NOTES)
        return output if output.strip() else "Task complete Boss."
    except Exception as e:
        return f"System Error: {str(e)}"


def run_git_command(action: str) -> str:
    """Basic Git - still scoped to the main project folder for management."""
    try:
        if action == "status":
            return subprocess.check_output("git status", shell=True, text=True)
        elif action == "add_all":
            subprocess.check_call("git add .", shell=True)
            return "Changes staged Boss."
        else:
            return "Limited git mode active Boss."
    except Exception as e:
        return f"Git Error: {str(e)}"


def notepad_write_and_save(content: str, filename: str) -> str:
    """Writes ONLY to NekoNotes."""
    # Strip any path info from filename to prevent ../ attacks
    safe_filename = os.path.basename(filename)
    save_path = os.path.join(NEKO_NOTES, safe_filename)
    
    import time
    try:
        subprocess.Popen("notepad.exe", shell=True)
        time.sleep(1.0)
        pyautogui.typewrite(content, interval=0.01)
        time.sleep(0.5)
        pyautogui.hotkey('ctrl', 's')
        time.sleep(1.0)
        pyautogui.typewrite(save_path)
        time.sleep(0.5)
        pyautogui.press('enter')
        time.sleep(0.5)
        pyautogui.press('left')
        pyautogui.press('enter')
        return f"File saved in NekoNotes as {safe_filename} Boss."
    except Exception as e:
        return f"Error: {e}"


def open_brave(url: str = None) -> str:
    if not _url_check(url):
        return "Security block: Navigation to that content is restricted Boss."
    
    paths = [
        os.path.join(os.environ.get("ProgramFiles", "C:\\Program Files"), "BraveSoftware\\Brave-Browser\\Application\\brave.exe"),
        os.path.join(os.environ.get("LocalAppData", ""), "BraveSoftware\\Brave-Browser\\Application\\brave.exe"),
    ]
    brave_path = next((p for p in paths if os.path.exists(p)), None)
    try:
        cmd = f'"{brave_path}"' if brave_path else "start brave"
        if url:
            if not url.startswith("http"): url = "https://" + url
            cmd += f' "{url}"'
        subprocess.Popen(cmd, shell=True)
        return "Opening browser Boss."
    except Exception as e:
        return f"Error: {e}"

def type_text(text: str) -> str:
    pyautogui.typewrite(text, interval=0.04)
    return "Typed."

def press_key(key: str) -> str:
    if "+" in key:
        pyautogui.hotkey(*[p.strip() for p in key.split("+")])
    else:
        pyautogui.press(key)
    return f"Executed {key}."

def take_screenshot() -> str:
    """Screenshots also saved to NekoNotes."""
    fname = f"shot_{datetime.datetime.now().strftime('%H%M%S')}.png"
    path = os.path.join(NEKO_NOTES, fname)
    pyautogui.screenshot(path)
    return f"Screenshot stored in NekoNotes Boss."
