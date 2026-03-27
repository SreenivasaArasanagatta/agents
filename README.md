# Calculator Agent — AWS Strands + Bedrock Claude Opus

A sample calculator agent built with the [Strands Agents SDK](https://strandsagents.com/) and powered by the **Anthropic Claude Opus** model via **Amazon Bedrock**.

The agent exposes four arithmetic tools (add, subtract, multiply, divide) and uses natural-language understanding to select the right tool for each user query.

## Prerequisites

- **Python 3.10+**
- **AWS credentials** configured via `aws configure`, environment variables (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`), or an IAM role.
- **Claude Opus model access** enabled in Amazon Bedrock in the `us-west-2` region. Follow the [AWS documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/model-access-modify.html) to enable model access.

## Setup

```bash
# Clone or navigate to the project directory
cd calculator_agent/..

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # macOS / Linux

# Install dependencies
pip install -r requirements.txt
```

## Usage

Run the agent interactively:

```bash
python -m calculator_agent.agent
```

Then type math questions at the prompt:

```
Calculator Agent (powered by Claude Opus on AWS Bedrock)
Type a math question or 'quit' to exit.

You: What is 125 plus 375?
500.0

You: Multiply 12 by 8 and then subtract 15
81.0

You: Divide 100 by 3
33.333333...

You: quit
Goodbye!
```

## Project Structure

```
calculator_agent/
  __init__.py        # Package init
  tools.py           # Custom @tool-decorated arithmetic functions
  agent.py           # Agent setup (BedrockModel + Claude Opus) and REPL
requirements.txt     # Python dependencies
README.md            # This file
```

## Changing the Model or Region

Edit `calculator_agent/agent.py` to adjust the Bedrock model or AWS region:

```python
bedrock_model = BedrockModel(
    model_id="us.anthropic.claude-opus-4-v1",  # change model here
    region_name="us-west-2",                    # change region here
)
```

See the [Strands model providers documentation](https://strandsagents.com/docs/user-guide/concepts/model-providers/amazon-bedrock/) for all available options.
