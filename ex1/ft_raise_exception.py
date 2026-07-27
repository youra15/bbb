def input_temperature(temp_str):
    try:
        temperature = int(temp_str)
        if temperature > 40:
            raise ValueError(f"{temperature}°C is too hot for plants (max 40°C)")
        elif temperature < 0:
            raise ValueError(f"{temperature}°C is too cold for plants (min 0°C)")
        elif 0 <= temperature <= 40:
            return temperature
    except ValueError as e:
        print("Caught input_temperature error:", e)

def test_temperature():
    print("=== Garden Temperature Checker ===\n")

    valid_input = "25"
    print(f"Input data is '{valid_input}'")
    temperature = input_temperature(valid_input)
    print(f"Temperature is now {temperature}°C")

    print()

    invalid_input = "abc"
    print(f"Input data is '{invalid_input}'")
    input_temperature(invalid_input)

    print()

    toohot_input = "100"
    print(f"Input data is '{toohot_input}'")
    input_temperature(toohot_input)

    print()

    toocold_input = "-50"
    print(f"Input data is '{toocold_input}'")
    input_temperature(toocold_input)

    print()

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
