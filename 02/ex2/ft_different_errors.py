def garden_operations(operation_number: int) -> None:
    match operation_number:
        case 0:
            int("abc")
        case 1:
            1 / 0
        case 2:
            with open("/non/existent/file"):
                return
        case 3:
            # Mix incompatible operands deliberately to demonstrate TypeError.
            "2" + 2  # type: ignore[operator]


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    for operation_number in (0, 1, 2, 3, 4):
        print(f"Testing operation {operation_number}...")
        try:
            garden_operations(operation_number)
        except ValueError as error:
            print(f"Caught ValueError: {error}")
        except ZeroDivisionError as error:
            print(f"Caught ZeroDivisionError: {error}")
        except FileNotFoundError as error:
            print(f"Caught FileNotFoundError: {error}")
        except TypeError as error:
            print(f"Caught TypeError: {error}")
        else:
            print("Operation completed successfully")

    print("Testing one handler for multiple error types...")
    for operation_number in (0, 1):
        try:
            garden_operations(operation_number)
        except (ValueError, ZeroDivisionError) as error:
            print(f"Caught ValueError or ZeroDivisionError: {error}")

    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
