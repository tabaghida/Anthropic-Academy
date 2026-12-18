from config import client, model
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat(messages, system=None):
    pararms = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
    }
    if system:
        pararms["system"] = system
    message = client.messages.create(**pararms)
    return message.content[0].text

def  stream_chat(messages, system=None):
    pararms = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
    }
    if system:
        pararms["system"] = system
    with client.messages.stream(**pararms) as stream:
        char_count = 0
        for text in stream.text_stream:
            print(text, end="")
            char_count += len(text)
            if char_count >= 50:
                print()
                char_count = 0
        print()
        print("done!")