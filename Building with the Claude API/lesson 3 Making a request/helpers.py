import json
from anthropic.types import Message
from config import client, model
from datetime import datetime
from anthropic.types import ToolParam

def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
    if not date_format:
        raise ValueError("date_format cannot be empty")
    return datetime.now().strftime(date_format)

get_current_datetime_schema = ToolParam({
  "name": "get_current_datetime",
  "description": "Get the current date and time, formatted as a string. Use this whenever the answer depends on the current date or time, such as 'what day is it?', or to resolve relative dates like 'tomorrow' or 'in 3 weeks'. The value is the local time of the machine running the tool, which may differ from the user's time zone, and the output has no UTC offset. It does not convert time zones or do date arithmetic.",
  "input_schema": {
    "type": "object",
    "properties": {
      "date_format": {
        "type": "string",
        "description": "Python strftime format string that controls the output, e.g. '%Y-%m-%d' for 2026-12-21, '%H:%M' for 14:30, or '%A' for the weekday name. Must not be empty. Omit to use the default, '%Y-%m-%d %H:%M:%S'.",
        "default": "%Y-%m-%d %H:%M:%S"
      }
    },
    "required": [],
  }
})
def add_user_message(messages, message):
    user_message = {
        "role": "user", 
        "content": message.content if isinstance(message, Message) else message
        }
    messages.append(user_message)

def add_assistant_message(messages, message):
    assistant_message = {
        "role": "assistant", 
        "content": message.content if isinstance(message, Message) else message
        }
    messages.append(assistant_message)

def chat(messages, system=None, stop_sequences=None, tools=None):
    pararms = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
    }
    if system:
        pararms["system"] = system
    if stop_sequences:
        pararms["stop_sequences"] = stop_sequences
    if tools:
        pararms["tools"] = tools
    message = client.messages.create(**pararms)
    return message

def text_from_message(message):
    return "\n".join([block.text for block in message.content if block.type == "text"])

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

def generate_dataset():
    prompt = """
       Generate an evaluation dataset for a prompt evaluation. The dataset will be used to evaluate prompts that generate Python, JSON, or Regex specifically for AWS-related tasks. Generate an array of JSON objects, each representing task that requires Python, JSON, or a Regex to complete.

       Example output:
       ```json
       [
         {
           "task": "Description of task",
           "format": "json" or "python", or "regex"
         },
         ...additional
       ]
       ```

       * Focus on tasks that can be solved by writing a single Python function, a single JSON object, or a single regex
       * Focus on tasks that do not require writing much code

       Please generate 3 objects.
       """

    messages = []

    add_user_message(messages, prompt)
    add_assistant_message(messages, "```json")

    response = chat(messages, stop_sequences=["```"])

    return json.loads(text_from_message(response))

def run_conversation(messages): 
    while True:
        response = chat(messages, tools=[get_current_datetime_schema])
        add_assistant_message(messages, response)
        print(text_from_message(response))
        
        if(response.stop_reason != "tool_use"):
            break
        
        tool_results = run_tools(response)
        add_user_message(messages, tool_results)

def run_tool(tool_name, tool_input):
    if tool_name == "get_current_datetime":
        return get_current_datetime(**tool_input)
    

def run_tools(message):
    tool_requests = [
        block for block in message.content if block.type == "tool_use"
    ]
    tool_result_blocks = []

    for tool_request in tool_requests:
        try:
            tool_output = run_tool(tool_request.name, tool_request.input)
            tool_result_block = {
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": tool_output if isinstance(tool_output, str) else json.dumps(tool_output),
                "is_error": False
            }
        except Exception as e:
            tool_result_block = {
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": f"Error: {e}",
                "is_error": True
            }

        tool_result_blocks.append(tool_result_block)

    return tool_result_blocks
