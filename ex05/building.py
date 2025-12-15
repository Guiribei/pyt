import sys


def counter(input_string: str) -> None:
    """
    Count and display various character categories in the provided string.

    The function calculates and prints the total number of characters,
    as well as the counts of upper-case letters, lower-case letters,
    punctuation characters, spaces, and digits.

    Args:
        input_string (str): The string to be analyzed.

    Returns:
        None: This function does not return a value;
        it prints the results directly.
    """
    upper_count = sum(1 for ch in input_string if ch.isupper())
    lower_count = sum(1 for ch in input_string if ch.islower())
    punct_count = sum(1 for ch in input_string if ch in
                      '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~')
    digit_count = sum(1 for ch in input_string if ch.isdigit())
    space_count = sum(1 for ch in input_string if ch.isspace())

    total_chars = len(input_string)
    print(f"The text contains {total_chars} characters:")
    print(f"{upper_count} upper letters")
    print(f"{lower_count} lower letters")
    print(f"{punct_count} punctuation marks")
    print(f"{space_count} spaces")
    print(f"{digit_count} digits")


def parse_entry() -> str:
    """
    Retrieve a single input string from command-line
    arguments or prompt the user if none is provided.

    If no command-line arguments are given, the user
    is prompted to input a string.

    If more than one command-line argument is provided,
    an AssertionError is raised.

    Returns:
        str: The input string obtained from the user or
        the command-line.

    Raises:
        AssertionError: If more than one command-line
        argument is provided.
    """
    if len(sys.argv) < 2:
        input_string = input("Please provide a string: ")
    elif len(sys.argv) > 2:
        raise AssertionError("More than one argument provided.")
    else:
        input_string = sys.argv[1]
    return input_string


def main():
    """
    Main entry point for the script.

    Calls `parse_entry()` and then passes that string
    to the `counter()`.
    """
    try:
        input_string = parse_entry()
        counter(input_string)

    except Exception as ex:
        print(f"AssertionError: {ex}")


if __name__ == "__main__":
    main()
