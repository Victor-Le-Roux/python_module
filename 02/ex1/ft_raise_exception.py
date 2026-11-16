def test_temperature():
    try:
        value = input("Input data for the temperature : ")
        temp = int(value)
        if temp < 40 and temp > 0:
            print(f"Input data is : '{value}'")
            print(f"Temperature is now {value}°C")
            return True

    except ValueError:
        print(f"Input data is : '{value}'")
        print(f"Caught input_temperature error: \
invalid literal for int() with base 10 `{value}`")
        return False

def input_temperature():
    if test_temperature():

if __name__ == "__main__":
    print(test_temperature())
