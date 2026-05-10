def input_temperature(temp_str: str) -> int:
    temp_val = int(temp_str)

    if temp_val > 40:
        raise ValueError(f"{temp_val}°C is too hot for plants (max 40°C)")
    elif temp_val < 0:
        raise ValueError(f"{temp_val}°C is too cold for plants (min 0°C)")
    else:
        return temp_val


def test_temperature() -> None:
    test = ["25", "abc", "100", "-50"]
    for i in test:
        print(f"\nInput data is '{i}'")
        try:
            print(f"Temperature is now {input_temperature(i)}°C")
        except ValueError as error:
            print(f"Caught input_temperature error: {error}")

    print("\nAll tests completed program didn't crash!")


if __name__ == "__main__":
    test_temperature()
