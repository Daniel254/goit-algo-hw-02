"""Palindrome checker using deque data structure."""

from collections import deque


def is_palindrome(input_string):
    """Check if a string is a palindrome using a double-ended queue.

    The function is case-insensitive and ignores spaces.

    Args:
        input_string (str): String to check.

    Returns:
        bool: True if the string is a palindrome, False otherwise.
    """
    # Prepare string: remove spaces and convert to lowercase
    cleaned_string = ''.join(input_string.split()).lower()

    # Create a double-ended queue and add all characters
    char_deque = deque(cleaned_string)

    # Compare characters from both ends of the queue
    while len(char_deque) > 1:
        # Remove and compare characters from the beginning and end
        first_char = char_deque.popleft()
        last_char = char_deque.pop()

        if first_char != last_char:
            return False

    # If all characters matched, the string is a palindrome
    return True


def main():
    """Run the palindrome checker with test cases and interactive mode."""
    print("Palindrome Checker using deque")

    # Test cases
    test_cases = [
        "radar",
        "A man a plan a canal Panama",
        "hello",
        "Madam",
        "race car",
        "Was it a car or a cat I saw",
        "No lemon no melon",
        "Python",
        "deed",
        "level",
        "12321",
        "12345"
    ]

    print("\nAutomatic testing:\n")
    for test_string in test_cases:
        result = is_palindrome(test_string)
        status = "PALINDROME" if result else "✗ NOT palindrome"
        print(f"{status:20} | '{test_string}'")

    # Interactive mode
    print("Interactive mode")
    print("Enter a string to check (or 'q' to quit)\n")

    try:
        while True:
            user_input = input("Enter string: ").strip()

            if user_input.lower() == 'q':
                print("Goodbye!")
                break

            if not user_input:
                print("Empty string. Try again.\n")
                continue

            result = is_palindrome(user_input)

            if result:
                print(f"String '{user_input}' is a PALINDROME!\n")
            else:
                print(f"String '{user_input}' is NOT a palindrome.\n")

    except KeyboardInterrupt:
        print("\nProgram interrupted by user")


if __name__ == "__main__":
    main()
