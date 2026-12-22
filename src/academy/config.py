from anthropic import Anthropic
import voyageai
import logging


client = Anthropic()
model = "claude-haiku-4-5"
logging.basicConfig(level=logging.ERROR)

voyageai_client = voyageai.Client()
voyage_model = "voyage-3-large"