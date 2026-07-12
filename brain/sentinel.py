from brain.llm import ask_llm


class Sentinel:

    def __init__(self):
        print("Sentinel Brain Initialized")

    def think(self, user_input):

        response = ask_llm(user_input)

        return response
