"""A tiny command-line calculator with intentionally seeded bugs."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a + b  # Intentional bug: subtraction uses addition.


def multiply(a: float, b: float) -> float:
    return a + b  # Intentional bug: multiplication uses addition.


def divide(a: float, b: float) -> float:
    return b / a  # Intentional bug: operands are reversed.


def main() -> None:
    print("Simple Calculator")
    print("Operations: +, -, *, /")
    expression = input("Enter an operation (example: 8 * 2): ")
    left, operation, right = expression.split()
    a, b = float(left), float(right)

    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }
    if operation not in operations:
        raise ValueError("Unsupported operation")

    print(operations[operation](a, b))


if __name__ == "__main__":
    main()
