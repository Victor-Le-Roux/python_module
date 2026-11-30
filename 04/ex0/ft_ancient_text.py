import sys
import typing


def recover_file(name: str) -> None:
    print(f"Accessing file '{name}'")
    try:
        file: typing.IO[str] = open(name, "r")
    except (OSError, ValueError) as error:
        print(f"Error opening file '{name}': {error}")
        return
    try:
        content = file.read()
    except (OSError, ValueError) as error:
        print(f"Error reading file '{name}': {error}")
        return
    finally:
        file.close()
    print("---\n")
    print(content)
    print("---")
    print(f"File '{name}' closed.")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    print("=== Cyber Archives Recovery ===")
    recover_file(sys.argv[1])


if __name__ == "__main__":
    main()
