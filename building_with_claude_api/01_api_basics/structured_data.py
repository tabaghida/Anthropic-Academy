from academy.chat import add_assistant_message, add_user_message, chat, text_from_message
def main():
    messages  = []
    add_user_message(messages, "Generate a very short event bridge rule as json")
    add_assistant_message(messages, "```json")

    answer = chat(messages, stop_sequences=["```"])

    print(text_from_message(answer))

if __name__ == "__main__":
    main()