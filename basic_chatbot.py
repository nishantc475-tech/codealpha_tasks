#basic_chatbot

def chatbot():
    print("=" * 50)
    print("🤖 Welcome to Python Chatbot")
    print("Type 'bye' to exit.")
    print("=" * 50)

    while True:
        user = input("\nYou: ").lower()

        if user == "hello" or user == "hi":
            print("Bot: Hello! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm fine, thank you!")

        elif user == "what is your name":
            print("Bot: I am a Rule-Based Chatbot.")

        elif user == "who made you":
            print("Bot: I was created using Python.")

        elif user == "python":
            print("Bot: Python is an easy and powerful programming language.")

        elif user == "help":
            print("Bot: You can ask me:")
            print("- Hello")
            print("- How are you")
            print("- What is your name")
            print("- Who made you")
            print("- Python")
            print("- Bye")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()


