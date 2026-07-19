from brain.planner import Planner
from brain.memory import Memory
from brain.conversation import Conversation
from brain.llm import LLM


class Sentinel:
    """
    Main orchestrator of the Sentinel AI system.
    """

    def __init__(self):

        # Core modules
        self.memory = Memory()
        self.conversation = Conversation()

        # AI
        self.llm = LLM()
        self.planner = Planner(self.llm)

    def think(self, user_input: str) -> str:

        print("\n========== NEW REQUEST ==========")
        print(f"User Input : {user_input}")

        self.conversation.add_message("user", user_input)

        print("\n[Planner] Classifying intent...")

        intent = self.planner.classify(user_input)

        print(f"[Planner] Intent = {intent}")

        if intent == "STORE_MEMORY":

            print("\n[LLM] Extracting memory...")

            memory = self.llm.extract_memory(user_input)

            print(f"[Memory Extracted] {memory}")

            for key, value in memory.items():
                self.memory.set(key, value)

            print("[Memory] Saved.")

        print("\n[Conversation] Building prompt...")

        prompt = self.conversation.build_prompt(
            user_input=user_input,
            memory=self.memory.show()
        )

        print("\n========== PROMPT ==========")
        print(prompt)
        print("========== END PROMPT ==========\n")

        print("[LLM] Generating response...")

        response = self.llm.chat(prompt)

        print("\n========== RESPONSE ==========")
        print(response)
        print("==============================\n")

        self.conversation.add_message("assistant", response)

        return response
