from src.chatbot_service import ChatbotService

chatbot = ChatbotService()

print("=" * 60)
print("Travel Spend Chatbot")
print("Type 'exit' to quit")
print("=" * 60)

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    response = chatbot.answer_question(question)

    if response["success"]:
        print("Bot:", response["answer"])
    else:
        print("Bot:", response["message"])