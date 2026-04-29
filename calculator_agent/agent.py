import os

import anthropic

from .tools import TOOL_DEFINITIONS, execute_tool

SYSTEM_PROMPT = (
    "You are a calculator assistant. Your job is to help users perform arithmetic "
    "calculations. You have access to four tools: add, subtract, multiply, and divide. "
    "Use the appropriate tool for each operation the user requests. For complex "
    "expressions, break them into individual operations and chain the results. "
    "Always show the final numeric answer clearly."
)

MODEL = "claude-sonnet-4-20250514"


def create_client() -> anthropic.Anthropic:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Set the ANTHROPIC_API_KEY environment variable before running."
        )
    return anthropic.Anthropic(api_key=api_key)


def run_agent_turn(
    client: anthropic.Anthropic,
    messages: list[dict],
) -> str:
    """Send messages to Claude and handle the tool-use loop until a final text reply."""
    while True:
        response = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            tools=TOOL_DEFINITIONS,
            messages=messages,
        )

        if response.stop_reason == "tool_use":
            tool_results = []
            assistant_content = response.content

            for block in assistant_content:
                if block.type == "tool_use":
                    result = execute_tool(block.name, block.input)
                    tool_results.append(
                        {
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": result,
                        }
                    )

            messages.append({"role": "assistant", "content": assistant_content})
            messages.append({"role": "user", "content": tool_results})
            continue

        text_parts = [
            block.text for block in response.content if block.type == "text"
        ]
        final_text = "\n".join(text_parts)

        messages.append({"role": "assistant", "content": response.content})
        return final_text


def main():
    client = create_client()
    messages: list[dict] = []

    print("Calculator Agent (powered by Claude via the Anthropic SDK)")
    print("Type a math question or 'quit' to exit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break

        messages.append({"role": "user", "content": user_input})

        reply = run_agent_turn(client, messages)
        print(f"Agent: {reply}\n")


if __name__ == "__main__":
    main()
