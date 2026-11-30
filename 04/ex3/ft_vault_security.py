def secure_archive(
    name: str, action: str = "read", content: str = ""
) -> tuple[bool, str]:
    try:
        if action == "read":
            with open(name, "r") as file:
                return (True, file.read())
        if action == "write":
            with open(name, "w") as file:
                file.write(content)
            return (True, "Content successfully written to file")
    except (OSError, ValueError) as error:
        return (False, f"{error}")
    return (False, f"Unknown action: '{action}'")


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/shadow"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    result = secure_archive("ancient_fragment.txt", "read")
    print(result)

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    success, content = result
    if success:
        print(secure_archive("new_fragment.txt", "write", content))
    else:
        print("No content to write: the previous read failed")


if __name__ == "__main__":
    main()
