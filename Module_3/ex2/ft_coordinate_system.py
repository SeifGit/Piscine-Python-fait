import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        try:
            coordinate = input("Enter new coordinates as floats"
                               "in format 'x,y,z':").split(",")
            x, y, z = coordinate
            current = x
            try:
                x_f = float(x)
                current = y
                y_f = float(y)
                current = z
                z_f = float(z)
                return x_f, y_f, z_f
            except ValueError as e:
                print(f"Error on parameter '{current}': {e}")
        except ValueError:
            print("Invalid syntax")


def main() -> None:
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    x1, y1, z1 = get_player_pos()
    print("Got a first tuple:", (x1, y1, z1))
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    result1 = math.sqrt(x1**2+y1**2+z1**2)
    print("Distance to center:", round(result1, 4))
    print("\nGet a second set of coordinates")
    x2, y2, z2 = get_player_pos()
    result2 = math.sqrt((x2-x1)**2+(y2-y1)**2+(z2-z1)**2)
    print("Distance between the 2 sets of coordinates:", round(result2, 4))


if __name__ == "__main__":
    main()
