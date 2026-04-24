import sys


class ItemError(Exception):
    def __init__(self, message):
        super().__init__(message)


def ft_inventory_system() -> None:
    k = True
    args = sys.argv[1:]
    inven: dict = {}
    while k:
        try:
            for item in args[:]:
                if ':' not in item:
                    args.remove(item)
                    raise ItemError(f"Error - invalid parameter '{item}'")
                name, quantity_str = item.split(':')
                if name in inven:
                    args.remove(item)
                    raise ItemError(f"Redundant item '{name}' - discarding")
                args.remove(item)
                inven[name] = int(quantity_str)
            k = False
        except ItemError as e:
            print(e)
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
    print(f"Got inventory: {inven}")
    print(f"Item list: {list(inven.keys())}")
    print(f"Total quantity of the {len(inven)} items: {sum(inven.values())}")
    for item in inven:
        print(f"Item {item} represents", end=" ")
        print(round((inven[item]/sum(inven.values())) * 100, 1))
    if inven:
        all_values = list(inven.values())
        ma = all_values[0]
        all_names = list(inven.keys())
        for i in all_values[1:]:
            if ma <= i:
                ma = i
        for i in all_names[:]:
            if inven[i] == ma:
                print(f"Item most abundant: {i} with quantity {ma}")
                break
        ma = all_values[0]
        for i in all_values[1:]:
            if ma >= i:
                ma = i
        for i in all_names[:]:
            if inven[i] == ma:
                print(f"Item most abundant: {i} with quantity {ma}")
                break
    inven.update({"magic_item": 1})
    print(f"Updated inventory: {inven}")


if __name__ == "__main__":
    ft_inventory_system()
