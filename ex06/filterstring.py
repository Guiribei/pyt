import sys


def main():
    """
    Prints words that have length greater then the given number
    as second argument.

    Expects exactly 2 command-line arguments:
        1) A string S (words separated by spaces).
        2) An integer N.

    Raises:
        AssertionError: If the number of arguments is not 2, or if
        the second argument is not an integer.

    The function then splits the string S into words, checks which
    words are longer than N, and prints them as a list.
    """
    if len(sys.argv) != 3:
        raise AssertionError("the arguments are bad")

    s = sys.argv[1]
    try:
        n = int(sys.argv[2])
    except ValueError:
        raise AssertionError("the arguments are bad")

    words = [word for word in s.split() if (lambda word: len(word) > n)(word)]
    print(words)


if __name__ == "__main__":
    try:
        main()
    except AssertionError as error:
        print(f"AssertionError: {error}")
