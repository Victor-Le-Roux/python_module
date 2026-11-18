import sys

if __name__ == "__main__":
    num_arg = len(sys.argv)
    if num_arg < 2:
        print("No arguments provided!")
        print(f"Total arguments: {num_arg} ")
    else:
        print(f"Program name: {sys.argv[0]}")
        print(f"Arguments received: {num_arg - 1}")
        for i in range(1, num_arg):
            print(f"Argument {i}: {sys.argv[i]}")
        print(f"Total arguments: {num_arg} ")
