from academy.chat import add_user_message, chat, text_from_message

def main():
    messages = []
    add_user_message(messages, "How do I solve 5x + 2 = 3 for x?")
    #without propmt
    answer = chat(messages)
    print(text_from_message(answer))

    print("-------------------------------------------------------------------------------")
    #with prompt
    # With system prompt
    system = """
    You are a patient math tutor.
    Do not directly answer a student's questions.
    Guide them to a solution step by step.
    """
    answer = chat(messages, system)
    print(text_from_message(answer))

if __name__ == "__main__":
    main()