
def test_temperature():
    try:
        value = input("Input data for the temperature : ")
        if int(value):
            print(f"Input data is : '{value}'")
            print(f"Temperature is now {value}°C")

    except ValueError:
        print(f"Input data is : '{value}'")
        print(f"Caught input_temperature error: \
invalid literal for int() with base 10 `{value}`")


if __name__ == "__main__":
    test_temperature()
