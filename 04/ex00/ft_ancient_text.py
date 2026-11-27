import sys

if __name__ == "__main__":
    print("=== Cyber Archives Recovery ===\n")
    print(f"Accessing file '{sys.argv[1]}'")
    print("---\n")
    with open(f"{sys.argv[1]}") as file:
        content = file.read()
        print(content)
    print("---")
    file.close()
