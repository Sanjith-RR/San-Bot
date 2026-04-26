import time
from brain import think, reset_history

def run_test(name, prompt, follow_up=None):
    print(f"\n--- TEST: {name} ---")
    print(f"Prompt: {prompt}")
    reset_history()
    
    response = think(prompt)
    print(f"Neko: {response}")
    
    if follow_up:
        print(f"Follow-up: {follow_up}")
        response = think(follow_up)
        print(f"Neko: {response}")
    
    return response

def test_all():
    print("=== STARTING END-TO-END CAPABILITY TEST ===")
    
    # 1. Info Retrieval
    run_test("Info Search", "Search for the current weather in London.")

    # 2. Notepad Automation
    run_test("Notepad", "Write 'Neko is online' to a file named 'status.txt' and save it.")

    # 3. System Command with Confirmation
    run_test("Command + Confirm", "List the files in this directory.", follow_up="Yes, go ahead.")

    # 4. Multi-step Git
    run_test("Git Sequence", "Check git status and then stage all changes.", follow_up="Yes, proceed.")

    # 5. Browser Control
    run_test("Browser", "Open ChatGPT in Brave.")

    # 6. System Diagnostics
    run_test("Diagnostics", "Run a system diagnostic.")

    print("\n=== ALL TESTS COMPLETE ===")

if __name__ == "__main__":
    test_all()
