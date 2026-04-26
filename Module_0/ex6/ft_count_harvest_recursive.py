def recurs(a):
    if a < 1:
        return
    recurs(a - 1)
    print("Day", a)


def ft_count_harvest_recursive():
    a = int(input("Days until harvest: "))
    recurs(a)
    print("Harvest time!")
