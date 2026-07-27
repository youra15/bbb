def input_temperature(temp_str):
    try:
        temperature = int(temp_str)
        return temperature
    except ValueError as e:
        print("Caught input_temperature error:", e)

def test_temperature():
    print("=== Garden Temperature ===\n")

    valid_input = "25"
    print(f"Input data is '{valid_input}'")
    temperature = input_temperature(valid_input)
    print(f"Temperature is now {temperature}°C")

    print()

    invalid_input = "abc"
    print(f"Input data is '{invalid_input}'")
    input_temperature(invalid_input)

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
