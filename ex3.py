"""Bracket symmetry checker using stack data structure."""


def check_brackets(expression):
    """Check if brackets in expression are symmetric and properly paired.

    Args:
        expression (str): String containing brackets and other characters.

    Returns:
        str: "Symmetric" if brackets are properly paired, "Asymmetric" otherwise.
    """
    stack = []
    bracket_pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }
    opening_brackets = set('([{')

    for char in expression:
        if char in opening_brackets:
            stack.append(char)
        elif char in bracket_pairs:
            if not stack:
                return "Asymmetric"
            if stack[-1] == bracket_pairs[char]:
                stack.pop()
            else:
                return "Asymmetric"

    if stack:
        return "Asymmetric"
    else:
        return "Symmetric"


def main():
    """Run the bracket symmetry checker with test cases and interactive mode."""
    print("Bracket Symmetry Checker")

    test_cases = [
        "( ){[ 1 ]( 1 + 3 )( ){ }}",
        "( 23 ( 2 - 3);",
        "( 11 }",
        "{[()]}",
        "((()))",
        "([)]",
        "{[(])}",
        "(((",
        ")))",
        "",
        "no brackets here",
        "{[()(){}[]]}",
    ]

    print("\nAutomatic testing:\n")
    for expression in test_cases:
        result = check_brackets(expression)
        print(f"{result:12} | '{expression}'")

    print("\nInteractive mode")
    print("Enter an expression to check (or 'q' to quit)\n")

    try:
        while True:
            user_input = input("Enter expression: ").strip()

            if user_input.lower() == 'q':
                print("\nGoodbye!")
                break

            if not user_input:
                print("Empty string. Try again.\n")
                continue

            result = check_brackets(user_input)
            print(f"Result: {result}\n")

    except KeyboardInterrupt:
        print("\nProgram interrupted by user")


if __name__ == "__main__":
    main()
