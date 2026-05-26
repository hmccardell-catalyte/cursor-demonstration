print("Hello, World!")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def print_stats(numbers_list):
    """
    Prints basic statistics (sum, mean, median, mode, min, max) for a list of numbers.

    Args:
        numbers_list (list): A list of numeric values.

    Returns:
        None. Prints the statistics to the console.
    """
    if not numbers_list:
        print("List is empty.")
        return

    n = len(numbers_list)
    total = sum(numbers_list)
    mean = total / n

    sorted_numbers = sorted(numbers_list)
    # Median
    if n % 2 == 1:
        median = sorted_numbers[n // 2]
    else:
        median = (sorted_numbers[n // 2 - 1] + sorted_numbers[n // 2]) / 2

    # Mode
    freq = {}
    for num in numbers_list:
        freq[num] = freq.get(num, 0) + 1
    max_count = max(freq.values())
    mode = [k for k, v in freq.items() if v == max_count]
    if len(mode) == 1:
        mode = mode[0]  # Single mode value
    # else: list of multimodes

    print(f"Sum: {total}")
    print(f"Mean: {mean}")
    print(f"Median: {median}")
    print(f"Mode: {mode}")
    print(f"Min: {min(numbers_list)}")
    print(f"Max: {max(numbers_list)}")


print_stats(numbers)
