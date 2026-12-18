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
        try:
            content = file.read()
        finally:
            file.close()
    except (OSError, ValueError) as error:
        print(f"Error reading file '{name}': {error}")
        return
    print("---")
    print(content, end="" if not content or content.endswith("\n") else "\n")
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
