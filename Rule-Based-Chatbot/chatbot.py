
import json

# Load FAQ data
with open("sample_faq.json", "r", encoding="utf-8") as file:
    data = json.load(file)

greetings = data["greetings"]
faqs = data["faqs"]


def chatbot():
    print("\n===== FAQ CHATBOT =====")
    print("Hello! Welcome to our FAQ Assistant.")
    print("Type 'exit' to stop the chatbot.\n")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input == "exit":
            print("Bot: Thank you for using our chatbot!")
            break

        elif user_input in greetings:
            print("Bot: Hello! How can I help you today?")

        else:
            found = False

            for faq in faqs:
                if user_input in faq["question"].lower():
                    print("Bot:", faq["answer"])
                    found = True
                    break

            if not found:
                print("Bot: Sorry, I don't understand your question.")


if __name__ == "__main__":
    chatbot()
