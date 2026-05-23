import sys


def main() -> None:
    print("Command Quest ===")
    list_argv = sys.argv
    print("Program name:", list_argv[0])
    if list_argv[1:]:
        print(f"Arguments received: {len(list_argv[1:])}")
        arg = 1
        for i in list_argv[1:]:
            print(f"Argument {arg}: {i}")
            arg += 1
    else:
        print("No arguments provided!")
    print(f"Total arguments: {len(list_argv)}")


if __name__ == "__main__":
    main()
