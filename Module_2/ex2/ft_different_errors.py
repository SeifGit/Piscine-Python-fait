def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        10 / 0
    elif operation_number == 2:
        open('myfile.txt')
    elif operation_number == 3:
        1 + "2"
    else:
        return


def test_error_types() -> None:
    lst = [0, 1, 2, 3, 4]

    for i in lst:
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, TypeError) as e:
            print(f"Caught {e.__class__.__name__}: {e}")
        else:
            print("Operation completed successfully")

    print("\nAll error types tested successfully! ")


if __name__ == '__main__':
    test_error_types()
