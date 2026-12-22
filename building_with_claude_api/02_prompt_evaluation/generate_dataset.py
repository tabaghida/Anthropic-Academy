"""Generate a small evaluation dataset with Claude and save it to data/dataset.json."""

import json
from pathlib import Path

from academy.chat import add_assistant_message, add_user_message, chat, text_from_message

DATASET_PATH = Path(__file__).parent / "data" / "dataset.json"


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


def main():
    dataset = generate_dataset()
    with open(DATASET_PATH, "w") as f:
        json.dump(dataset, f, indent=2)


if __name__ == "__main__":
    main()
