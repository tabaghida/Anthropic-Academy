from anthropic import Anthropic
import logging

client = Anthropic()
model = "claude-haiku-4-5"
logging.basicConfig(level=logging.ERROR)