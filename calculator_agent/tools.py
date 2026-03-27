from strands import tool


@tool
def add(a: float, b: float) -> float:
    """Add two numbers together.

    Args:
        a: The first number
        b: The second number
    """
    return a + b


@tool
def subtract(a: float, b: float) -> float:
    """Subtract the second number from the first.

    Args:
        a: The number to subtract from
        b: The number to subtract
    """
    return a - b


@tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together.

    Args:
        a: The first number
        b: The second number
    """
    return a * b


@tool
def divide(a: float, b: float) -> float:
    """Divide the first number by the second.

    Args:
        a: The dividend (number to be divided)
        b: The divisor (number to divide by). Must not be zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
