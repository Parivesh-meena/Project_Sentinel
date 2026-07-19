class MemoryExtractor:
    """
    Extracts useful long-term information from user conversations.

    Responsibilities:
    - Analyze user input.
    - Extract structured information worth remembering.
    - Return the extracted memory.

    Does NOT:
    - Save memory.
    - Read memory.
    - Call the LLM directly.
    """

    def __init__(self):
        pass

    def extract(self, user_input: str) -> dict:
        """
        Extract memory from user input.

        Example:
            "My name is Parivesh"
            -> {"name": "Parivesh"}

        NOTE:
        AI-based extraction will be implemented later.
        """

        return {}
