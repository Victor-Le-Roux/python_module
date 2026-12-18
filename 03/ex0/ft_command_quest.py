import sys


if __name__ == "__main__":
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    num_arg = len(sys.argv)
    if num_arg == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {num_arg - 1}")
        index = 1
        while index < num_arg:
            print(f"Argument {index}: {sys.argv[index]}")
            index += 1
    print(f"Total arguments: {num_arg}")
