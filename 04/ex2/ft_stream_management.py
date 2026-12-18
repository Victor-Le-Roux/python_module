import sys
import typing


def print_error(message: str) -> None:
    print(f"[STDERR] {message}", file=sys.stderr)


def recover_file(name: str) -> str | None:
    print(f"Accessing file '{name}'")
    try:
        file: typing.IO[str] = open(name, "r")
    except (OSError, ValueError) as error:
        print_error(f"Error opening file '{name}': {error}")
        return None
    try:
        try:
            content = file.read()
        finally:
            file.close()
    except (OSError, ValueError) as error:
        print_error(f"Error reading file '{name}': {error}")
        return None
    show_content(content)
    print(f"File '{name}' closed.")
    return content


def show_content(content: str) -> None:
    print("---")
    print(content, end="" if not content or content.endswith("\n") else "\n")
    print("---")


def transform(content: str) -> str:
    new_content = content.replace("\n", "#\n")
    if content and not content.endswith("\n"):
        new_content += "#"
    return new_content


def ask_file_name() -> str:
    sys.stdout.write("Enter new file name (or empty): ")
    # No newline at the end of the prompt: flush() forces its display
    sys.stdout.flush()
    try:
        line = sys.stdin.readline()
    except KeyboardInterrupt:
        print()
        return ""
    except (OSError, ValueError) as error:
        print_error(f"Error reading input: {error}")
        return ""
    if not line:
        # Empty string without "\n": end of file (Ctrl+D)
        print()
    return line.rstrip("\n")


def save_file(name: str, content: str) -> bool:
    print(f"Saving data to '{name}'")
    try:
        file: typing.IO[str] = open(name, "w")
    except (OSError, ValueError) as error:
        print_error(f"Error opening file '{name}': {error}")
        return False
    try:
        # close() can fail too: it writes the data still in the buffer
        try:
            file.write(content)
        finally:
            file.close()
    except (OSError, ValueError) as error:
        print_error(f"Error writing file '{name}': {error}")
        return False
    return True


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    content = recover_file(sys.argv[1])
    if content is None:
        return

    new_content = transform(content)
    print("Transform data:")
    show_content(new_content)

    new_name = ask_file_name()
    if not new_name:
        print("Not saving data.")
    elif save_file(new_name, new_content):
        print(f"Data saved in file '{new_name}'.")
    else:
        print("Data not saved.")


if __name__ == "__main__":
    main()
