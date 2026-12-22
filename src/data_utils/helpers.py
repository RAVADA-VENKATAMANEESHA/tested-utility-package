
def calculate_average(numbers):
    """
    Calculate the average of a list of numbers.
    """

    if not numbers:
        raise ValueError("The list cannot be empty")

    return sum(numbers) / len(numbers)


def remove_duplicates(items):
    """
    Remove duplicate items while preserving their order.
    """
    return list(dict.fromkeys(items))


def count_frequency(items):
    """
    Count how many times each item appears.
    """
    frequency = {}

    for item in items:
        frequency[item] = frequency.get(item, 0) + 1

    return frequency
