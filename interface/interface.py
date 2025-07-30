import json
from llra_core import process_prompt

MEMORY_FILE = "memory/memory.json"

def load_memory():
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

def log_interaction(memory, prompt, response):
    memory["log"].append({
        "prompt": prompt,
        "response": response
    })

def main():
    print("Welcome to FirstLight. Type 'exit' to quit.")
    memory = load_memory()

    while True:
        prompt = input("You > ").strip()
        if prompt.lower() in ["exit", "quit"]:
            break

        response = process_prompt(prompt, memory)
        print("FirstLight >", response)

        log_interaction(memory, prompt, response)
        save_memory(memory)

if __name__ == "__main__":
    main()

