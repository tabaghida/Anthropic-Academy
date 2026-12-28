"""Building message lists and calling the Messages API."""

from anthropic.types import Message
from anthropic.types.beta import BetaMessage

from academy.config import client, model


# region Message helpers

def add_user_message(messages, message):
    user_message = {
        "role": "user", 
        "content": message.content if isinstance(message, (Message, BetaMessage)) else message
        }
    messages.append(user_message)


def add_assistant_message(messages, message):
    assistant_message = {
        "role": "assistant", 
        "content": message.content if isinstance(message, (Message, BetaMessage)) else message
        }
    messages.append(assistant_message)


def text_from_message(message):
    return "\n".join([block.text for block in message.content if block.type == "text"])

# endregion


# region API calls

def chat(messages, system=None, stop_sequences=None, tools=None):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
    }
    if system:
        params["system"] = system
    if stop_sequences:
        params["stop_sequences"] = stop_sequences
    if tools:
        params["tools"] = tools

    message = client.messages.create(**params)
    return message


def chat_with_thinking(messages, system=None, stop_sequences=None, tools=None, thinking=False, thinking_budget=1024):
    params = {
        "model": model,
        "max_tokens": 4000,
        "messages": messages,
    }
    if system:
        params["system"] = system
    if stop_sequences:
        params["stop_sequences"] = stop_sequences
    if tools:
        params["tools"] = tools
    if thinking:
        params["thinking"] = {
            "type": "enabled",
            "budget_tokens": thinking_budget,
        }
        
    message = client.messages.create(**params)
    return message


def chat_with_caching(messages, system=None, stop_sequences=None, tools=None, thinking=False, thinking_budget=1024):
    params = {
        "model": model,
        "max_tokens": 4000,
        "messages": messages,
    }
    if system:
        params["system"] = [
            {
                "type": "text",
                "text": system, 
                "cache_control": {"type": "ephemeral", "ttl": "1h"}
            }
        ]
    if stop_sequences:
        params["stop_sequences"] = stop_sequences
    if tools:
        tool_clone = tools.copy()
        last_tool = tool_clone[-1].copy()
        last_tool["cache_control"] = {
            "type": "ephemeral",
            "ttl": "1h"
        }
        tool_clone[-1] = last_tool
        params["tools"] = tool_clone
    if thinking:
        params["thinking"] = {
            "type": "enabled",
            "budget_tokens": thinking_budget,
        }
        
    message = client.messages.create(**params)
    return message

def ask(question: str, system=None) -> str : 
    if not question:
        raise ValueError("Ask something!")
    
    messages = []
    add_user_message(messages, question)
    
    answer = chat(messages, system=system)
    
    return text_from_message(answer)

# endregion


# region Streaming

def chat_stream(
    messages,
    system=None,
    stop_sequences=None,
    tools=None,
    tool_choice=None,
    betas=[]):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
    }
    if system:
        params["system"] = system
    if stop_sequences:
        params["stop_sequences"] = stop_sequences
    if tools:
        params["tools"] = tools
    if tool_choice:
        params["tool_choice"] = tool_choice
    if betas:
        params["betas"] = betas
    return client.beta.messages.stream(**params)


def stream_chat(messages, system=None):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
    }
    if system:
        params["system"] = system
    with client.messages.stream(**params) as stream:
        char_count = 0
        for text in stream.text_stream:
            print(text, end="")
            char_count += len(text)
            if char_count >= 50:
                print()
                char_count = 0
        print()
        print("done!")

# endregion
