"""
Neko — Phase 1 Local Agentic AI
──────────────────────────────────
Wake word  : "Neko"
STT        : faster-whisper (local)
LLM        : Groq (llama-3.3-70b)
Tools      : OS control, web search, system info
TTS        : edge-tts (Microsoft Neural voices, free)

Run:  python main.py
      python main.py --text     ← text mode (no mic, great for testing)
"""

import sys
import time
from brain   import think, reset_history
from speaker import speak

TEXT_MODE = "--text" in sys.argv


def text_loop():
    """Simple text-input loop for testing without a mic."""
    print("\n[Neko TEXT MODE] Type your command. 'quit' to exit. 'reset' to clear history.\n")
    while True:
        try:
            cmd = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break
        if not cmd:
            continue
        if cmd.lower() == "quit":
            speak("Goodbye.")
            break
        if cmd.lower() == "reset":
            reset_history()
            print("[History cleared]")
            continue
        response = think(cmd)
        speak(response)


def voice_loop():
    """Full voice loop — wake word → command → respond."""
    from listener import listen_for_wake_word, capture_command

    speak("Neko online. Say 'Neko' to activate me.")

    while True:
        try:
            # Block until wake word heard
            listen_for_wake_word()

            speak("Yes?")
            command = capture_command()

            if not command.strip():
                speak("I didn't catch that. Try again.")
                continue

            # Special commands
            if any(x in command.lower() for x in ["goodbye", "shut down", "exit", "bye"]):
                speak("Going offline. Call me when you need me.")
                break

            if "reset" in command.lower() and "history" in command.lower():
                reset_history()
                speak("Conversation history cleared.")
                continue

            # Normal LLM + tool flow
            response = think(command)
            speak(response)

        except KeyboardInterrupt:
            print("\n[Interrupted]")
            speak("Goodbye.")
            break
        except Exception as e:
            print(f"[Error] {e}")
            speak("Something went wrong. I'm still listening.")
            time.sleep(1)


if __name__ == "__main__":
    if TEXT_MODE:
        text_loop()
    else:
        voice_loop()
