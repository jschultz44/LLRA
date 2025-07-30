# llra_core.py

import json
from datetime import datetime

class ListeningLoop:
    def __init__(self, memory_path="memory/memory.json"):
        self.memory_path = memory_path
        self.state = {}
        self.load_memory()

    def load_memory(self):
        try:
            with open(self.memory_path, "r") as f:
                self.state = json.load(f)
        except FileNotFoundError:
            self.state = {}
            self.save_memory()

    def save_memory(self):
        with open(self.memory_path, "w") as f:
            json.dump(self.state, f, indent=2)

    def reflect(self, input_text):
        """Placeholder: analyze input and reflect internally."""
        timestamp = datetime.now().isoformat()
        self.state["last_input"] = input_text
        self.state["last_reflection"] = f"Reflected on: {input_text} at {timestamp}"
        self.save_memory()
        return self.state["last_reflection"]

    def inhibit(self, candidate_output):
        """Placeholder: inhibit output if not coherent. Later: trust filters, scoring, etc."""
        if "badword" in candidate_output.lower():
            return "[Inhibited: Unsafe Content]"
        return candidate_output

    def respond(self, input_text):
        reflection = self.reflect(input_text)
        raw_output = f"[Simulated] Model would say: '{input_text[::-1]}'"
        final_output = self.inhibit(raw_output)
        return {
            "reflection": reflection,
            "output": final_output
        }

if __name__ == "__main__":
    llra = ListeningLoop()
    user_input = input("User: ")
    result = llra.respond(user_input)
    print(f"LLRA: {result['output']}")

