# ==========================================
# PROJECT 1: RULE-BASED AI CHATBOT
# DecodeLabs Artificial Intelligence
# ==========================================

print("=" * 45)
print("       WELCOME TO AI CHATBOT")
print("=" * 45)

# Step 1: Knowledge Base
responses = {

    "hello": "Hello! Welcome to AI Chatbot.",

    "hi": "Hi there! How can I help you?",

    "how are you": "I am doing great! Thanks for asking.",

    "what is your name": "I am a Rule-Based AI Chatbot.",

    "who created you": "I was created using Python.",

    "help": "I can answer greetings and basic questions.",

    "what can you do": "I can chat using predefined rules.",

    "thank you": "You're welcome! Happy to help.",

    "good morning": "Good morning! Have a nice day.",

    "good night": "Good night! Take care.",

    "where are you from": "I live inside your computer!",

    "bye": "Goodbye! Have a nice day."
}

# Step 2: Continuous Loop
while True:

    # Step 3: User Input
    raw_input = input("\nYou: ")

    # Step 4: Input Sanitization
    user_input = raw_input.lower().strip()

    # Step 5: Exit Strategy
    if user_input in ["exit", "quit", "bye"]:
        print("Bot: Goodbye! Have a nice day.")
        break

    # Step 6: Dictionary Lookup and Fallback
    reply = responses.get(
        user_input,
        "Sorry, I don't understand that. Please try again."
    )

    # Step 7: Display Response
    print("Bot:", reply)

print("\nChatbot stopped successfully!")