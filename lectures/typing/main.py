from utils import build_histogram, summary


if __name__ == '__main__':
    print(summary([1, 2, 3]))

    # Try pulling the argument out into a variable
    print(build_histogram({
        "a": 2,
        "b": 3,
        "c": 4,
    }))
