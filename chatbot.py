print("Welcome to AI Chatbot!")
print("Type 'exit' to stop the chatbot.\n")

while True:

    user_input = input("User: ").lower()

    if user_input == "hi" or user_input == "hello":
        print("Bot: Hello!")

    elif user_input == "how are you":
        print("Bot: I am fine. How about you?")

    elif user_input == "i am fine" or user_input == "fine" or user_input == "good":
        print("Bot: That's great to hear!")
        print("Bot: Type 'help' to know my features.")

    elif (
        user_input == "your name"
        or user_input == "what is your name"
        or user_input == "who are you"
        or user_input == "tell me your name"
    ):

        print("Bot: I am a Rule-Based Chatbot.")

    elif (
        user_input == "help"
        or user_input == "your features"
        or user_input == "what can you do"
        or user_input == "features"
    ):

        print("Bot: My features are:")
        print("- Greetings")
        print("- Simple conversation")
        print("- Answering basic questions")
        print("- Exit command")

    elif (
        user_input == "bye"
        or user_input == "exit"
        or user_input == "quit"
        or user_input == "close"
        or user_input == "stop"
    ):

        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")