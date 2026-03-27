from strands import Agent
from strands.models import BedrockModel

from .tools import add, subtract, multiply, divide

SYSTEM_PROMPT = (
    "You are a calculator assistant. Your job is to help users perform arithmetic "
    "calculations. You have access to four tools: add, subtract, multiply, and divide. "
    "Use the appropriate tool for each operation the user requests. For complex "
    "expressions, break them into individual operations and chain the results. "
    "Always show the final numeric answer clearly."
)

bedrock_model = BedrockModel(
    model_id="us.anthropic.claude-opus-4-v1",
    region_name="us-west-2",
)

agent = Agent(
    model=bedrock_model,
    system_prompt=SYSTEM_PROMPT,
    tools=[add, subtract, multiply, divide],
)


def main():
    print("Calculator Agent (powered by Claude Opus on AWS Bedrock)")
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

        agent(user_input)
        print()


if __name__ == "__main__":
    main()
