def get_response(user_input):
    """
    Generate a chatbot response based on user input.
    
    Args:
        user_input (str): The user's message
        
    Returns:
        str: The chatbot's response
    """
    # Convert input to lowercase for case-insensitive matching
    user_input = user_input.lower().strip()
    
    # Define predefined responses
    if user_input in ["hello", "hi", "hey", "hola"]:
        return "Hi! How can I help you today?"
    elif user_input in ["how are you", "how are you doing", "how's it going"]:
        return "I'm fine, thanks! How are you doing?"
    elif user_input in ["bye", "goodbye", "see you", "farewell"]:
        return "Goodbye! Have a great day!"
    elif user_input in ["what's your name", "who are you", "tell me your name"]:
        return "I'm ChatBot, your friendly rule-based assistant!"
    elif user_input in ["thank you", "thanks", "appreciate it"]:
        return "You're welcome! Happy to help!"
    elif user_input == "":
        return "Please say something!"
    else:
        return "I'm not sure how to respond to that. Try saying 'hello', 'how are you', or 'bye'."


def run_chatbot():
    """
    Run the chatbot in a loop until the user says goodbye.
    """
    print("=" * 50)
    print("Welcome to the Simple Rule-Based Chatbot!")
    print("=" * 50)
    print("Try saying: 'hello', 'how are you', 'bye', etc.")
    print("-" * 50)
    
    while True:
        # Get user input
        user_input = input("You: ").strip()
        
        # Get and display bot response
        response = get_response(user_input)
        print(f"ChatBot: {response}")
        
        # Exit condition
        if user_input.lower() in ["bye", "goodbye", "see you", "farewell"]:
            break
    
    print("=" * 50)
    print("Thanks for chatting with me! Goodbye!")
    print("=" * 50)


if __name__ == "__main__":
    run_chatbot()