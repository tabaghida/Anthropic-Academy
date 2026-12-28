import asyncio
import re

import pytest

from mcp_server import mcp

PROMPTS = ["format", "summarize"]


def render(name):
    result = asyncio.run(mcp.get_prompt(name, {"doc_id": "report.pdf"}))
    return result.messages[0]


@pytest.mark.parametrize("name", PROMPTS)
def test_prompt_contains_the_document_id(name):
    message = render(name)
    assert message.role == "user"
    assert "report.pdf" in message.content.text


@pytest.mark.parametrize("name", PROMPTS)
def test_prompt_only_names_real_tools(name):
    tools = {tool.name for tool in asyncio.run(mcp.list_tools())}
    mentioned = set(re.findall(r"'(\w+)'? tool", render(name).content.text))
    assert mentioned, "the prompt should name a tool in quotes"
    assert mentioned <= tools


def test_every_prompt_is_tested():
    names = {prompt.name for prompt in asyncio.run(mcp.list_prompts())}
    assert names == set(PROMPTS)


def test_unknown_document_is_an_error():
    with pytest.raises(Exception, match="not found"):
        asyncio.run(mcp.call_tool("read_doc_contents", {"doc_id": "nope"}))