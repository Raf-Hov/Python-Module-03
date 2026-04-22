import sys


class ArgumentError(Exception):
    def __init__(self, message: str = "No arguments provided!"):
        super().__init__(message)


def ft_command_quest() -> None:
    print("=== Command Quest ===")
    arr = sys.argv
    k = len(arr)
    index = 0
    print(f"Program name: {arr[0][2:]}")
    try:
        if k < 2:
            raise ArgumentError()
        print(f"Arguments received: {k - 1}")
        for i in arr[1:]:
            index += 1
            print(f"Argument {index}: {i}")
    except ArgumentError as e:
        print(e)
    finally:
        print(f"Total arguments: {k}")


if __name__ == "__main__":
    ft_command_quest()
