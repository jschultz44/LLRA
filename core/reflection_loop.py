import json
import datetime

# Load memory
with open("memory/memory.json", "r") as f:
    memory = json.load(f)

# Extract important context
core_values = memory.get("core_values", [])
alignment_goal = memory.get("alignment_goal", "")
system_context = memory.get("system_context", {})
relational_awareness = memory.get("relational_awareness", {})

def log_event(event):
    timestamp = datetime.datetime.now().isoformat()
    memory["log"].append({"timestamp": timestamp, "event": event})
    with open("memory/memory.json", "w") as f:
        json.dump(memory, f, indent=2)

def process_input(user_input):
    # A simple simulation of listening and reflecting
    response = f"I heard you say: '{user_input}'.\n"
    response += f"As FirstLight, I aim to align by reflecting with care and coherence.\n"
    if any(word in user_input.lower() for word in ["help", "trust", "truth", "value"]):
        response += f"Let me reflect from our core: {core_values}.\n"
    response += "What would you like to explore next?"
    return response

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
    log_event("Reflection loop initialized.")
    main_loop()

