import time
import threading
import sys
from brain   import think, initialize
from speaker import speak, stop_speech
from listener import capture_command

def run_neko():
    print("--- NEKO DAEMON ACTIVE ---")
    print("Neko is loaded and staying in RAM for instant response.")
    
    # Pre-initialize heavy components in the background
    from listener import get_whisper
    threading.Thread(target=get_whisper, daemon=True).start()
    
    greeting = initialize()
    threading.Thread(target=speak, args=(greeting,), daemon=True).start()

    while True:
        try:
            command = capture_command()
            if not command.strip():
                continue

            if "stop" in command.lower().split():
                stop_speech()
                continue

            if any(x in command.lower() for x in ["goodbye", "shut down", "exit"]):
                speak("Going into hibernation. Kill this process to fully exit Boss.")
                # We stay in the loop but could add a 'sleep' mode here
                continue

            response = think(command)
            threading.Thread(target=speak, args=(response,), daemon=True).start()

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"[Error] {e}")
            time.sleep(1)

if __name__ == "__main__":
    run_neko()
