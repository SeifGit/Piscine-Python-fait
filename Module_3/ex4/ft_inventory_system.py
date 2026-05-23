import sys


def main() -> None:
    print("=== Inventory System Analysis ===")

    inventory: dict[str, int] = {}
    for i in sys.argv[1:]:
        if ":" not in i:
            print(f"Error - invalid parameter '{i}'")
            continue
        item = i.split(":")
        if len(item) != 2:
            print(f"Error - invalid parameter '{i}'")
            continue
        name = item[0]
        qtity = item[1]
        if name in inventory:
            print(f"Redundant item {name} - discarding")
            continue
        try:
            quantity = int(qtity)
            inventory[name] = quantity
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
    if not inventory:
        return

    item_keys = list(inventory.keys())
    print(f"Got inventory: {inventory}")
    print("Item list:", item_keys)
    qty = inventory.values()
    total_qty = sum(qty)

    max_value = None
    max_name = ""
    min_value = None
    min_name = ""
    print(f"Total quantity of the {len(item_keys)} items: {total_qty}")
    for name in item_keys:
        nb = inventory[name]

        pct = round((nb * 100) / total_qty, 1)
        print(f"Item {name} represents {pct}%")
        if max_value is None or nb > max_value:
            max_value = nb
            max_name = name
        if min_value is None or nb < min_value:
            min_value = nb
            min_name = name

    print(f"Item most abundant: {max_name} with quantity {max_value}")
    print(f"Item least abundant: {min_name} with quantity {min_value}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == '__main__':
    main()
