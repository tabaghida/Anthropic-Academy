"""A two-turn conversation: Claude keeps no memory, so we resend the whole history each time."""

from academy.chat import add_assistant_message, add_user_message, chat


def main():
    messages = []

    add_user_message(messages, "Define quantum computing in one sentence")

    answer = chat(messages)

    add_assistant_message(messages, answer)

    print(answer)

    add_user_message(messages, "tell me one more sentence")

    new_answer = chat(messages)

    add_assistant_message(messages, new_answer)

    print(new_answer)


if __name__ == "__main__":
    main()
