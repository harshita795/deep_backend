# AI Coding Agent

A command-line AI coding agent written in Python. Give it a task in plain English, and it inspects a project, reads and edits files, runs Python code, and uses the results as feedback until it has an answer, for example finding and fixing a bug.

It uses the OpenAI Python SDK to talk to models through [OpenRouter](https://openrouter.ai/), and it works through **function calling**: the model decides which tool to use, and my code runs it.

Built as part of the [Build an AI Agent in Python](https://www.boot.dev/courses/build-ai-agent-python) course on Boot.dev.

## How it works

1. You run the program with a prompt.
2. The prompt is sent to the model together with a system prompt and the schemas of the available tools.
3. The model either answers in plain text or asks to call one or more tools.
4. My code runs each requested tool and adds the result to the conversation.
5. Steps 3 and 4 repeat (a feedback loop) until the model gives a final answer or the iteration limit is reached.

```
User prompt -> LLM -> tool call? -- yes --> run tool -> add result to conversation -> LLM ...
                          |
                          no
                          v
                    final answer
```

## Tools the agent can call

| Tool | What it does |
| --- | --- |
| `get_files_info` | Lists files and directories, with sizes |
| `get_file_content` | Reads the contents of a file |
| `write_file` | Creates or overwrites a file |
| `run_python_file` | Runs a Python file and returns its output |

## Project structure

```
8_AI_Agent/
├── main.py                      # CLI entry point and agent loop
├── prompts.py                   # System prompt
├── config.py                    # Settings
├── call_function.py             # Dispatches tool calls from the model
├── functions/                   # The four tools
│   ├── get_files_info.py
│   ├── get_file_content.py
│   ├── write_file.py
│   └── run_python_file.py
├── calculator/                  # Sample project the agent works on (provided by Boot.dev)
├── test_get_files_info.py       # Test scripts, one per tool
├── test_get_file_content.py
├── test_write_file.py
├── test_run_python_file.py
├── pyproject.toml
└── uv.lock
```

## Getting started

### Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- A free [OpenRouter](https://openrouter.ai/) API key

### Setup

```bash
git clone https://github.com/harshita795/deep_backend.git
cd deep_backend/8_AI_Agent
uv sync
```

Create a `.env` file in the project folder:

```
OPENROUTER_API_KEY="your-api-key-here"
```

<!-- TODO: confirm the variable name matches the one used in your code -->

### Run

```bash
uv run main.py "explain what the calculator project does"
```

Show tool calls and extra details with the verbose flag:

```bash
uv run main.py "fix the bug in the calculator" --verbose
```

## Example

```
> uv run main.py "run the calculator tests" --verbose
 - Calling function: get_files_info
 - Calling function: run_python_file
Final response:
...
```

<!-- TODO: replace with real output from your own run -->

## Testing

Each tool has its own test script, so the functions can be checked without calling the model:

```bash
uv run test_get_files_info.py
uv run test_get_file_content.py
uv run test_write_file.py
uv run test_run_python_file.py
```

<!-- TODO: confirm these commands run in your project, and adjust if you use pytest -->

## Dependencies

- [`openai`](https://pypi.org/project/openai/): client used to call OpenRouter
- [`python-dotenv`](https://pypi.org/project/python-dotenv/): loads the API key from `.env`

## Limitations and safety

- This is a learning project, not a production tool or a secure sandbox.
- The agent can read, write and run Python files, so only point it at code you are happy for it to change.
- File access is limited to a fixed working directory. <!-- TODO: keep this line only if your code enforces it -->
- Free OpenRouter models are rate limited and results can vary between runs.

## What I learned

- How LLM agents work under the hood: a model, tools and a feedback loop
- Writing function declarations (JSON schemas) so a model can call my code
- Handling tool calls, tool results and conversation history
- Structuring a multi-directory Python project and managing dependencies with `uv`

## Possible improvements

- Convert the test scripts to `pytest` and run them in CI
- Validate tool arguments and handle malformed tool calls gracefully
- Support additional model providers

## Acknowledgements

Built following the Boot.dev course. The `calculator` sample project is provided by the course.
