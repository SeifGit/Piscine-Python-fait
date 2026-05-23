import sys
import typing


def main() -> None:
    try:
        file_name = sys.argv[1]
    except IndexError:
        print("Usage: ft_ancient_text.py <file>")
        return

    try:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{file_name}'\n")
        file_txt: typing.IO = open(file_name)

        text = file_txt.read()
        print(text)
    except (FileNotFoundError, PermissionError) as e:
        print(f"Error opening file '{file_name}': {e}")
    else:
        file_txt.close()
        print(f"\nFile '{file_name}' closed.")


if __name__ == '__main__':
    main()
