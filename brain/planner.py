class Planner:
    """
    Planner decides what Sentinel should do next.

    It does not understand language itself.
    It delegates intent classification to the LLM.
    """

    def __init__(self, llm):
        self.llm = llm

    def classify(self, user_input: str) -> str:

        result = self.llm.classify_intent(user_input)

        return result.get("intent", "UNKNOWN")
