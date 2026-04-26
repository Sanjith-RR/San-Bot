import subprocess
import pyautogui
import os
import datetime

# Map friendly names → Windows executables / commands
APP_MAP = {
    "brave":       "brave",
    "browser":     "brave",
    "notepad":     "notepad",
    "calculator":  "calc",
    "vscode":      "code",
    "explorer":    "explorer",
    "terminal":    "wt",          # Windows Terminal
    "cmd":         "cmd",
    "task manager":"taskmgr",
}


def open_application(name: str) -> str:
    """Open a Windows application by friendly name or executable."""
    key = name.lower().strip()
    exe = APP_MAP.get(key, key)   # fall back to raw name
    try:
        subprocess.Popen(exe, shell=True)
        return f"Opened {name}."
    except Exception as e:
        return f"Could not open {name}: {e}"


def open_brave(url: str = None) -> str:
    """Open the Brave browser, optionally to a specific URL."""
    # Common Brave installation paths on Windows
    paths = [
        os.path.join(os.environ.get("ProgramFiles", "C:\\Program Files"), "BraveSoftware\\Brave-Browser\\Application\\brave.exe"),
        os.path.join(os.environ.get("ProgramFiles(x86)", "C:\\Program Files (x86)"), "BraveSoftware\\Brave-Browser\\Application\\brave.exe"),
        os.path.join(os.environ.get("LocalAppData", ""), "BraveSoftware\\Brave-Browser\\Application\\brave.exe"),
    ]
    
    brave_path = None
    for p in paths:
        if os.path.exists(p):
            brave_path = p
            break
            
    try:
        if brave_path:
            cmd = f'"{brave_path}"'
            if url:
                if not url.startswith("http"):
                    url = "https://" + url
                cmd += f' "{url}"'
            subprocess.Popen(cmd, shell=True)
            return f"Opening Brave browser{' to ' + url if url else ''}."
        else:
            # Fallback to 'start' if path not found
            cmd = f"start brave"
            if url:
                if not url.startswith("http"):
                    url = "https://" + url
                cmd += f" {url}"
            subprocess.Popen(cmd, shell=True)
            return "Brave path not found, attempted launch via 'start brave'."
    except Exception as e:
        return f"Could not open Brave: {e}"


def type_text(text: str) -> str:
    """Type text at the current cursor position."""
    import time
    time.sleep(0.3)
    pyautogui.typewrite(text, interval=0.04)
    return f"Typed: {text}"


def press_key(key: str) -> str:
    """
    Press a key or key combo.
    Examples: 'enter', 'ctrl+c', 'alt+tab', 'win'
    """
    import time
    time.sleep(0.2)
    if "+" in key:
        parts = [p.strip() for p in key.split("+")]
        pyautogui.hotkey(*parts)
    else:
        pyautogui.press(key)
    return f"Pressed: {key}"


def take_screenshot() -> str:
    """Take a screenshot, save to Desktop."""
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    fname   = f"screenshot_{datetime.datetime.now().strftime('%H%M%S')}.png"
    path    = os.path.join(desktop, fname)
    pyautogui.screenshot(path)
    return f"Screenshot saved to {path}"
