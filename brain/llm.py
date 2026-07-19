import json

from google import genai
from config.config import GEMINI_API_KEY, MODEL_NAME


class LLM:

    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        self.model = MODEL_NAME

    def _generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )

        return response.text.strip()

    def chat(self, prompt: str) -> str:
        return self._generate(prompt)

    def classify_intent(self, user_input: str) -> dict:

        prompt = f"""
You are the planner for an AI robot named Sentinel.

Determine what the user wants.

Return ONLY valid JSON.

Available intents:

CHAT
STORE_MEMORY
RECALL_MEMORY
ROBOT_COMMAND
UNKNOWN

Example:

{{
    "intent":"CHAT"
}}

User:

{user_input}
"""

        result = self._generate(prompt)

        try:
            return json.loads(result)
        except Exception:
            return {"intent": "UNKNOWN"}

    def extract_memory(self, user_input: str) -> dict:

        prompt = f"""
Extract long-term memories from the user's message.

Rules:

- Return ONLY JSON.
- Store only facts useful in future conversations.
- If nothing should be remembered return {{}}

Examples:

User:
My name is Parivesh.

Output:
{{
    "name":"Parivesh"
}}

User:
I live in Mumbai.

Output:
{{
    "city":"Mumbai"
}}

User:
How are you?

Output:
{{}}

User:

{user_input}
"""

        result = self._generate(prompt)

        try:
            return json.loads(result)
        except Exception:
            return {}
