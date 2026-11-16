def garden_operations(operation_number):
    try:
        match operation_number:
            case 0:
                int("abc")
            case 1:
                1 / 0
            case 2:
                open("salut")
            case 3:
                2 + "2"
    except Exception as error:
        print(error)


if __name__ == "__main__":
    for i in range(3):
        garden_operations(i)
