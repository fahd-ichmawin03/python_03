import sys

if __name__ == "__main__":
    lst = sys.argv
    print("=== Command Quest ===")
    if len(lst) == 1:
        print("No arguments provided!")
        print("program name :", lst[0])
    else:
        print("program name :", lst[0])
        print("Arguments received:", len(lst) - 1)
        i = 1
        while i < len(lst):
            print(f"Argument {i}: {lst[i]}")
            i += 1
        print("Total arguments:", len(lst))
            