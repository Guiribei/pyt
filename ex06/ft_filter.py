def ft_filter(function_or_none, iterable):
    """
filter(function or None, sequence) --> filter object

Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""
    if function_or_none is None:
        return iter([item for item in iterable if item])
    else:
        return iter([item for item in iterable if function_or_none(item)])


# def main():
#     def is_even(num):
#         return num % 2 == 0
#     nums = [0, 1, 2, 3, 4, 5]
#     result = ft_filter(is_even, nums)
#     print(list(result))

#     mixed_list = [0, "", "Hello", None, 42, False, True, []]
#     result = ft_filter(None, mixed_list)
#     print(list(result))


# if __name__ == "__main__":
#     main()
