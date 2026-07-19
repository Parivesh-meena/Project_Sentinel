class Conversation:
    """
    Handles conversation history and prompt generation.
    """

    def __init__(self):
        self.history = []

    def add_message(self, role: str, message: str):
        self.history.append({
            "role": role,
            "message": message
        })

    def get_history(self):
        return self.history

    def clear(self):
        self.history = []

    def build_prompt(self, user_input: str, memory: dict) -> str:

        prompt = "You are Sentinel, a personal AI assistant.\n\n"

        prompt += "Known long-term memory:\n"

        if memory:
            for key, value in memory.items():
                prompt += f"- {key}: {value}\n"
        else:
            prompt += "None\n"

        prompt += "\nConversation History:\n"

        for msg in self.history:
            prompt += f"{msg['role'].capitalize()}: {msg['message']}\n"

        prompt += "\nAssistant:"

        return prompt
