import math


class SyntaxError(Exception):
    def __init__(self, message: str):
        super().__init__(message)


def get_player_pos() -> tuple[float, ...]:
    k = True
    result: list[float] = []
    while k:
        print("Enter new coordinates as floats", end="")
        user = input(" in format 'x,y,z': ")
        current = ""
        result: list[float] = []
        user = user.replace(" ", "") + " "
        try:
            for char in user:
                if char == ',' or char == ' ':
                    result.append(float(current))
                    current = ""
                    continue
                current += char
            k = False
        except SyntaxError as e:
            print(e)
        except ValueError:
            print(f"Error on parameter '{current}': could not", end=" ")
            print(f"convert string to float: '{current}'")
    return tuple(result)


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    res = get_player_pos()
    print(res)
    print(f"It includes: X={res[0]}, Y={res[1]}, Z={res[2]}")
    centr = math.sqrt((res[0] - 0)**2 + (res[1] - 0)**2 + (res[2] - 0)**2)
    print(f"Distance to center {centr}")
