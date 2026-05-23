import sys
import typing


def main() -> None:
    try:
        file_name = sys.argv[1]
    except IndexError:
        print("Usage: ft_archive_creation.py <file>")
        return

    try:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file '{file_name}'\n")
        file_txt: typing.IO = open(file_name)

        text = file_txt.read()
        print(text)
    except (FileNotFoundError, PermissionError) as e:
        print(f"Error opening file '{file_name}': {e}")
        return
    else:
        file_txt.close()
        print(f"\nFile '{file_name}' closed.")

    print("Transform data:")
    txt_split = text.splitlines()

    txt_split = [txt + "#" if txt != "" else "" for txt in txt_split]
    txt_split = '\n'.join(txt_split)
    print(txt_split)

    new_file_name = input("Enter new file name (or empty): ")

    if new_file_name:
        print(f"Saving data to '{new_file_name}'")
        new_file: typing.IO = open(new_file_name, "w")

        new_file.write(txt_split)

        new_file.close()
        print(f"Data saved in file '{new_file_name}'.")
    else:
        print("Not saving data.")


if __name__ == '__main__':
    main()
