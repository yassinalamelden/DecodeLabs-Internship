RESPONSES = {
    'hello': 'Hello! How can I help you today?',
    'hi': 'Hi there! What can I do for you?',
    'hey': 'Hey! How can I assist you?',
    'what is your name': 'I am RuleBot, your rule-based AI assistant.',
    'who are you': 'I am RuleBot, a rule-based AI assistant built for the DecodeLabs internship.',
    'how are you': 'I am functioning perfectly, thank you for asking!',
    'what can you do': 'I can respond to greetings, answer questions about myself, and handle simple commands. Type "help" for the full list.',
    'help': 'Available commands: hello, hi, hey, how are you, what is your name, who are you, what can you do, thanks, thank you, bye, goodbye, exit, quit',
    'thanks': 'You are welcome!',
    'thank you': 'You are welcome! Happy to help.',
    'bye': 'Goodbye! Have a great day.',
    'goodbye': 'Goodbye! See you next time.',
}

EXIT_COMMANDS = {'exit', 'quit'}
FALLBACK = "I do not understand that. Type 'help' to see what I can do."


def get_response(user_input: str) -> str:
    clean = user_input.lower().strip()
    return RESPONSES.get(clean, FALLBACK)


def main():
    print("RuleBot: Hello! I am RuleBot. Type 'help' for available commands, or 'exit' to quit.")
    while True:
        raw = input("You: ")
        clean = raw.lower().strip()
        if clean in EXIT_COMMANDS:
            print("RuleBot: Goodbye! Session ended.")
            break
        print(f"RuleBot: {get_response(raw)}")


if __name__ == "__main__":
    main()
