from academy.chat import add_user_message, stream_chat

def main():
    messsages = []

    add_user_message(messsages, "four sentence to describe a fake database")

    stream_chat(messsages)

if __name__ == "__main__":
    main()