# task_2_deque_palindrome.py
from collections import deque


def is_palindrome(text: str) -> bool:
    """
    Checks if text is a palindrome using deque.
    - case-insensitive
    - ignores spaces
    """
    normalized = "".join(ch.lower() for ch in text if not ch.isspace())
    d = deque(normalized)

    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True


def main() -> None:
    examples = [
        "А роза упала на лапу Азора",
        "Never odd or even",
        "Hello world",
        "abba",
        "ab ba",
        "abc cba",
    ]

    for s in examples:
        print(f"'{s}' -> {is_palindrome(s)}")

    user = input("\nEnter your string: ")
    print("Palindrome" if is_palindrome(user) else "Not a palindrome")


if __name__ == "__main__":
    main()
