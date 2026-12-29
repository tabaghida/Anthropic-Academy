# Anthropic Academy

My exercises from the Anthropic Academy courses.

## Layout

```
src/academy/                 Shared code, installed as the `academy` package
  config.py                  API client and model name
  chat.py                    Message helpers and Messages API calls (thinking, prompt caching)
  tools.py                   Tool functions, their schemas, run_tool / run_tools,
                             Files API helpers (upload, list, download, delete)
  conversation.py            Tool-use loops (run_conversation, run_conversation_stream)
  text_editor_tool.py        Local implementation of the text editor tool
  bm25_index.py              BM25 lexical search index
  vectorIndex.py             In-memory vector index for embeddings
  retriever.py               Hybrid retriever merging indexes with reciprocal rank fusion
  evaluation/                PromptEvaluator and its HTML report builder

building_with_claude_api/    "Building with the Claude API" course, one folder per topic
  01_api_basics/             First requests, system prompts, streaming, structured data
  02_prompt_evaluation/      Dataset generation and a hand-built eval
  03_prompt_engineering/     Evaluating a prompt with PromptEvaluator
  04_tool_use/               Custom tools, tool streaming, text editor, web search
                             main.py is the file Claude edits in text_editor_tool.ipynb
  05_rag/                    Chunking, embeddings, vector DB, BM25 and hybrid retrieval
                             over report.md
  06_features_of_claude/     Extended thinking, images, PDFs, citations, prompt caching,
                             Files API and code execution
                             (images/, earth.pdf and streaming.csv are the inputs)
  07_mcp/                    MCP chat app (server + client); a separate project
                             with its own pyproject.toml and .venv, see below
  08_agents/                 Workflows (parallelization, chaining, routing) and a
                             bike shop agent with its own tools
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
export ANTHROPIC_API_KEY=...
```

`pip install -e .` installs `src/academy` in editable mode, so every script and notebook
can `from academy.chat import chat` whatever folder it runs from, and your edits apply at once.

### MCP project (07_mcp)

`07_mcp/` needs Python 3.10–3.13 and its own dependencies, so it has its own venv.
Deactivate the root venv first, then:

```bash
cd building_with_claude_api/07_mcp
uv venv --python 3.13
source .venv/bin/activate
uv pip install -e .
echo 'ANTHROPIC_API_KEY=...' > .env
uv run main.py
```

## Running

```bash
python building_with_claude_api/01_api_basics/system_prompts.py
pytest
```

Notebooks read and write files relative to their own folder (e.g. `data/dataset_v2.json`).
