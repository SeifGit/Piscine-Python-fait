def input_temperature(temp_str: str) -> int:
    temp_val = int(temp_str)
    return temp_val


def test_temperature() -> None:
    try:
        print("Input data is '25'")
        print(f"Temperature is now {input_temperature('25')}°C")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")

    try:
        print("Input data is 'abc'")
        print(f"Temperature is now {input_temperature('abc')}°C")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")

    print("All tests completed program didn't crash!")


if __name__ == "__main__":
    test_temperature()
