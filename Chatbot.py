import datetime

def show_welcome_banner():
    """Displays a clean startup banner for the terminal."""
    print("=" * 50)
    print("🤖  CODEALPHA PYTHON INTERNSHIP - TASK 4")
    print("       Rule-Based Console Chatbot")
    print("=" * 50)
    print("Type 'help' to see available commands or 'bye' to exit.\n")

def get_bot_response(user_input):
    """Processes user input using if-elif rules and returns a response."""
    cleaned_input = user_input.lower().strip()

    # Core task rules
    if cleaned_input in ["hello", "hi", "hey"]:
        return "Hi!"
    elif cleaned_input in ["how are you", "how are you?", "how r u"]:
        return "I'm fine, thanks!"
    elif cleaned_input in ["bye", "goodbye", "exit"]:
        return "Goodbye!"

    # Extra interactive rules for a better LinkedIn demo
    elif cleaned_input in ["who are you", "what is your name"]:
        return "I'm a rule-based Python Chatbot built for my CodeAlpha Internship!"
    elif cleaned_input == "time":
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."
    elif cleaned_input == "help":
        return "Try saying: 'hello', 'how are you', 'who are you', 'time', or 'bye'."
    elif cleaned_input == "":
        return "Please type something so we can chat!"
    else:
        return "Sorry, I didn't understand that. Type 'help' to see what I can answer."

def run_chatbot():
    """Main conversation loop handling user input and bot output."""
    show_welcome_banner()

    while True:
        user_message = input("You : ")
        bot_reply = get_bot_response(user_message)
        print(f"Bot : {bot_reply}\n")

        # Exit condition
        if user_message.lower().strip() in ["bye", "goodbye", "exit"]:
            break

if __name__ == "__main__":
    run_chatbot()
    
