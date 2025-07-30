from core.llra_core import process_input, log_event
import datetime

def main_loop():
    print("🌅 FirstLight Listening Loop Activated.")
    print("Type 'exit' to end the session.\n")

    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == "exit":
            log_event("Session ended by user.")
            print("Goodbye for now. 🌙")
            break

        response = process_input(user_input)
        print(f"\nFirstLight: {response}\n")
        log_event(f"User input processed: '{user_input}'")

if __name__ == "__main__":
    log_event("Reflection loop launched via main.py")
    main_loop()

