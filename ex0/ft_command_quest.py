import sys

if __name__ == "__main__":

    my_args = sys.argv
    print("=== Command Quest ===")
    print(f"Program name: {my_args[0]}")
    if len(my_args) == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {len(my_args) - 1}")
        for i in range(1, len(my_args)):
            print(f"Argument {i}: {my_args[i]}")
    print(f"Total arguments: {len(my_args)}")
