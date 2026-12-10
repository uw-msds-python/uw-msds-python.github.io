# def summary(nums: list[int]) -> tuple[int, float, int, int]:
def summary(nums):
    """Provides a summary of a list of integers"""
    list_sum = sum(nums)
    return (list_sum, list_sum / len(nums), min(nums), max(nums))

# def build_histogram(dictionary: dict[Any, str | int]) -> dict[str | int, int]:
def build_histogram(dictionary):
    """Returns a histogram of the dictionary's values"""
    result = {}
    for v in dictionary.values():
        if v in result:
            result[v] += 1
        else:
            result[v] = 1
    return result

if __name__ == '__main__':
    print(summary([1, 2, 3]))

    # Try pulling the argument out into a variable
    print(build_histogram({
        "a": 2,
        "b": 3,
        "c": 4,
    }))
