import json

TOOL_DEFINITIONS = [
    {
        "name": "add",
        "description": "Add two numbers together.",
        "input_schema": {
            "type": "object",
            "properties": {
                "a": {"type": "number", "description": "The first number"},
                "b": {"type": "number", "description": "The second number"},
            },
            "required": ["a", "b"],
        },
    },
    {
        "name": "subtract",
        "description": "Subtract the second number from the first.",
        "input_schema": {
            "type": "object",
            "properties": {
                "a": {"type": "number", "description": "The number to subtract from"},
                "b": {"type": "number", "description": "The number to subtract"},
            },
            "required": ["a", "b"],
        },
    },
    {
        "name": "multiply",
        "description": "Multiply two numbers together.",
        "input_schema": {
            "type": "object",
            "properties": {
                "a": {"type": "number", "description": "The first number"},
                "b": {"type": "number", "description": "The second number"},
            },
            "required": ["a", "b"],
        },
    },
    {
        "name": "divide",
        "description": "Divide the first number by the second. The divisor must not be zero.",
        "input_schema": {
            "type": "object",
            "properties": {
                "a": {"type": "number", "description": "The dividend (number to be divided)"},
                "b": {"type": "number", "description": "The divisor (number to divide by)"},
            },
            "required": ["a", "b"],
        },
    },
]


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


TOOL_FUNCTIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}


def execute_tool(name: str, input_args: dict) -> str:
    """Run a tool by name and return the result as a JSON string."""
    func = TOOL_FUNCTIONS.get(name)
    if func is None:
        return json.dumps({"error": f"Unknown tool: {name}"})
    try:
        result = func(**input_args)
        return json.dumps({"result": result})
    except Exception as exc:
        return json.dumps({"error": str(exc)})
