import sys
import time
import threading
from brain   import think, reset_history, initialize
from speaker import speak, stop_speech, is_speaking

TEXT_MODE = "--text" in sys.argv


def text_loop():
    """Simple text-input loop."""
    greeting = initialize()
    speak(greeting)

    print("\n[Neko TEXT MODE] Type your command. 'quit' to exit.\n")
    while True:
        try:
            cmd = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break
        if not cmd:
            continue
        if cmd.lower() == "quit":
            stop_speech()
            speak("Goodbye boss.")
            break
        
        response = think(cmd)
        speak(response)


def voice_loop():
    """Voice loop with immediate start and interruption support."""
    from listener import capture_command

    # Custom startup
    greeting = initialize()
    # Speak without blocking so we can start listening immediately
    threading.Thread(target=speak, args=(greeting,), daemon=True).start()

    while True:
        try:
            # We are always listening. capture_command has the volume meter.
            command = capture_command()

            if not command.strip():
                continue

            # If the user says STOP, we immediately kill any speech
            if "stop" in command.lower().split():
                stop_speech()
                # We don't speak here to avoid starting a new speech cycle
                print(">>> System Interrupted")
                continue

            # Special commands
            if any(x in command.lower() for x in ["goodbye", "shut down", "exit", "bye"]):
                stop_speech()
                speak("Goodbye boss.")
                break

            # Normal LLM + tool flow
            response = think(command)
            
            # Start speech in a thread so we can listen for "STOP" while she talks
            threading.Thread(target=speak, args=(response,), daemon=True).start()

        except KeyboardInterrupt:
            stop_speech()
            break
        except Exception as e:
            print(f"[Error] {e}")
            time.sleep(1)


if __name__ == "__main__":
    if TEXT_MODE:
        text_loop()
    else:
        voice_loop()
