from random import randint as rn


def ft_data_alchemist() -> None:
    list_name = ['Alice',
                 'bob',
                 'Charlie',
                 'dylan',
                 'Emma',
                 'Gregory',
                 'john',
                 'kevin',
                 'Liam']
    list_capital = [x.capitalize() for x in list_name]
    list_onlycap = [x for x in list_name if x.istitle()]
    print("=== Game Data Alchemist ===")
    print(f"\nInitial list of players: {list_name}")
    print(f"New list with all names capitalized: {list_capital}")
    print(f"New list of capitalized names only: {list_onlycap}")
    first_dict = {i: rn(0, 1000) for i in list_capital}
    print(f"\nScore dict: {first_dict}")
    dict_vals = first_dict.values()
    average = sum(dict_vals) / len(first_dict)
    print(f"Score average is {round(average, 2)}")
    second_dict = {im: vl for im, vl in first_dict.items() if vl > average}
    print(f"High scores: {second_dict}")


if __name__ == "__main__":
    ft_data_alchemist()
