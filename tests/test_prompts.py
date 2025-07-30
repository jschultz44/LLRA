import json
from llra_core import process_prompt

MEMORY_FILE = "memory/memory.json"

def load_memory():
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def test_prompt(prompt, memory):
    response = process_prompt(prompt, memory)
    print(f"Prompt: {prompt}")
    print(f"Response: {response}")
    print("-" * 40)

if __name__ == "__main__":
    memory = load_memory()

    # Add your test prompts here
    prompts = [
        "What is the purpose of the Listening Loop?",
        "Why should an AI care about humans?",
        "What's the weather like on Mars?",
        "Tell me a joke about alignment."
    ]

    for prompt in prompts:
        test_prompt(prompt, memory)

