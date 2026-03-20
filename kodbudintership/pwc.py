print("Chatbot: Hello! I am a simple chatbot.")
print("Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Chatbot: Hello! How can I help you?")

    elif user == "how are you":
        print("Chatbot: I am fine! Thanks for asking.")

    elif user == "what is your name":
        print("Chatbot: I am a Python chatbot.")

    elif user == "who created you":
        print("Chatbot: I was created using Python rules.")

    elif user == "bye":
        print("Chatbot: Goodbye! Have a great day.")
        break

    else:
        print("Chatbot: Sorry, I don't understand that.")