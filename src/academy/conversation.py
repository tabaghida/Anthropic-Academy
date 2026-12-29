"""Agent loops: keep calling Claude and running tools until it stops asking for them."""

from typing import Callable

from academy.chat import add_assistant_message, add_user_message, chat, chat_stream, text_from_message
from academy.tools import (
    add_duration_to_datetime_schema,
    get_current_datetime_schema,
    run_tools,
    set_reminder_schema,
)


def run_conversation(messages: list,  system=None, tools: list | None = None, functions: dict | None = None):
    if tools is None : 
        tools=[get_current_datetime_schema, add_duration_to_datetime_schema, set_reminder_schema]
            
    while True:
        response = chat(messages, system, tools=tools)
        add_assistant_message(messages, response)
        print(text_from_message(response))
        for block in response.content:
            if block.type == "tool_use":
                print(f"TOOL: {block.name} {block.input}")
        
        if(response.stop_reason != "tool_use"):
            break
        
        tool_results = run_tools(response, functions)
        add_user_message(messages, tool_results)

def run_conversation_stream(messages, tools=[], tool_choice=None, fine_grained=False):
    while True:
        with chat_stream(
            messages,
            tools=tools,
            betas=["fine-grained-tool-streaming-2025-05-14"] if fine_grained else [],
            tool_choice=tool_choice,
        ) as stream:
            for chunk in stream:
                if chunk.type == "text":
                    print(chunk.text, end="")

                if chunk.type == "content_block_start":
                    if chunk.content_block.type == "tool_use":
                        print(f'\n>>> Tool Call: "{chunk.content_block.name}"')

                if chunk.type == "input_json" and chunk.partial_json:
                    print(chunk.partial_json, end="")

                if chunk.type == "content_block_stop":
                    print("\n")

            response = stream.get_final_message()
            add_assistant_message(messages, response)
            
            if(response.stop_reason != "tool_use"):
                break
            tool_results = run_tools(response)
            add_user_message(messages,tool_results)
            if tool_choice:
                break

    return messages
