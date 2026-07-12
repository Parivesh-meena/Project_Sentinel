from brain.sentinel import Sentinel


bot = Sentinel()

print("Sentinel Online")


while True:

    user = input("You: ")

    if user.lower() == "exit":
        print("Sentinel: Goodbye.")
        break

    response = bot.think(user)

    print("\nSentinel:", response)
