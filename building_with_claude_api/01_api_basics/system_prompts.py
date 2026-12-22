from academy.chat import add_user_message, chat

def main():
    messages = []
    add_user_message(messages, "How do I solve 5x + 2 = 3 for x?")
    #without propmt
    answer = chat(messages)
    print(answer)

    print("-------------------------------------------------------------------------------")
    #with prompt
    # With system prompt
    system = """
    You are a patient math tutor.
    Do not directly answer a student's questions.
    Guide them to a solution step by step.
    """
    answer = chat(messages, system)
    print(answer)

if __name__ == "__main__":
    main()