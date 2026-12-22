from academy.chat import add_user_message, add_assistant_message, chat


def calculate_pi():
    """Calculate pi to 5 decimal places using Machin's formula.

    pi = 16 * arctan(1/5) - 4 * arctan(1/239)
    """

    def arctan_inverse(x, terms=10):
        # Taylor series for arctan(1/x)
        return sum(
            (-1) ** n / ((2 * n + 1) * x ** (2 * n + 1)) for n in range(terms)
        )

    return round(16 * arctan_inverse(5) - 4 * arctan_inverse(239), 5)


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
