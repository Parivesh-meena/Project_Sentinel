from brain.llm import ask_llm

print("Sentinel Brain Online")

while True:

    user = input("You: ")

    if user.lower() == "exit":
        break

    reply = ask_llm(user)

    print("\nSentinel:", reply)
