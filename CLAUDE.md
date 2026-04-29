# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A calculator agent built with the **Anthropic Python SDK** and powered by **Claude Sonnet**. The agent understands natural-language math questions and dispatches to arithmetic tool functions using Claude's native tool-use capability.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Prerequisite:** Set `ANTHROPIC_API_KEY` before running.

```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

## Running

```bash
python -m calculator_agent.agent
```

## Architecture

```
calculator_agent/
  tools.py   # TOOL_DEFINITIONS (JSON schemas) + arithmetic functions + execute_tool()
  agent.py   # Anthropic client, tool-use loop (run_agent_turn), interactive REPL
  __init__.py
```

**Data flow:** User input → `run_agent_turn` → Claude Messages API (with tools) → if `stop_reason == "tool_use"`, `execute_tool()` runs locally and results are appended as `tool_result` blocks → loop repeats until Claude returns a text response.

Key points:
- **tools.py** — `TOOL_DEFINITIONS` holds the JSON schemas Claude receives. `execute_tool()` dispatches by name and always returns a JSON string (including errors).
- **agent.py** — `run_agent_turn` drives the multi-turn tool loop: it keeps sending messages back to Claude until `stop_reason != "tool_use"`. The full conversation history (`messages` list) accumulates in memory for the session, giving Claude context across turns.
- Complex expressions (e.g. "multiply 12 by 8 then subtract 15") are handled by Claude chaining multiple sequential tool calls within a single `run_agent_turn` invocation.

## Changing Model

Edit the `MODEL` constant in `calculator_agent/agent.py`:

```python
MODEL = "claude-sonnet-4-20250514"  # change model here
```
