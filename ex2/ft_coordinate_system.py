import math


class SyntaxError(Exception):
    def __init__(self, message: str):
        super().__init__(message)


def get_player_pos() -> tuple[float, ...]:
    k = True
    while k:
        print("Enter new coordinates as floats", end="")
        user = input(" in format 'x,y,z': ")
        current = ""
        result: list = []
        last: list = []
        user = user.replace(" ", "") + " "
        try:
            for char in user:
                if char == ',' or char == ' ':
                    result.append(current)
                    current = ""
                    continue
                current += char
            if len(result) <= 2:
                raise SyntaxError("Invalid syntax")
            for i in result:
                last.append(float(i))
            k = False
        except ValueError:
            print(f"Error on parameter '{i}': could not", end=" ")
            print(f"convert string to float: '{i}'")
        except SyntaxError as e:
            print(e)
    return tuple(last)


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    res = get_player_pos()
    print(f"Got a first tuple: {res}")
    print(f"It includes: X={res[0]}, Y={res[1]}, Z={res[2]}")
    centr = math.sqrt((res[0] - 0)**2 + (res[1] - 0)**2 + (res[2] - 0)**2)
    print(f"Distance to center {round(centr, 4)}")
    print("\nGet a second set of coordinates")
    res2 = get_player_pos()
    b1 = (res2[0] - res[0])**2
    centr = math.sqrt(b1 + (res2[1] - res[1])**2 + (res2[2] - res[2])**2)
    print("Distance between the 2 sets ", end="")
    print(f"of coordinates: {round(centr, 4)}")
