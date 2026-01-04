# task_3_stack_brackets.py
def is_balanced(expression: str) -> bool:
    """
    Returns True if brackets are symmetric/balanced.
    Supports (), [], {}
    Other characters are ignored.
    """
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    opening = set(pairs.values())

    for ch in expression:
        if ch in opening:
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()

    return len(stack) == 0


def main() -> None:
    tests = [
        "( ){[ 1 ]( 1 + 3 )( ){ }}",
        "( 23 ( 2 - 3);",
        "( 11 }",
        "([)]",   # wrong nesting
        "{[()()]}",  # ok
    ]

    for t in tests:
        result = "Симетрично" if is_balanced(t) else "Несиметрично"
        print(f"{t}: {result}")


if __name__ == "__main__":
    main()
