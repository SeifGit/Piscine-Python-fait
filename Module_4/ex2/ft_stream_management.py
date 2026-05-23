import sys
import typing


def main() -> None:
    try:
        file_name = sys.argv[1]
    except IndexError:
        print("[STDERR] Usage: ft_stream_management.py <file>",
              file=sys.stderr)
        return

    try:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file '{file_name}'\n")
        file_txt: typing.IO = open(file_name)

        text = file_txt.read()
        print(text)
    except (FileNotFoundError, PermissionError) as e:
        print(f"[STDERR] Error opening file '{file_name}': {e}",
              file=sys.stderr)
        return
    else:
        file_txt.close()
        print(f"\nFile '{file_name}' closed.")

    print("Transform data:")
    txt_split = text.splitlines()

    txt_split = [txt + "#" if txt != "" else "" for txt in txt_split]
    txt_split = '\n'.join(txt_split)
    print(txt_split)

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()

    response = sys.stdin.readline()

    new_file_name = response.strip('\n')

    try:
        if new_file_name:
            print(f"Saving data to '{new_file_name}'")
            new_file: typing.IO = open(new_file_name, "w")

            new_file.write(txt_split)

            new_file.close()
            print(f"Data saved in file '{new_file_name}'.")
        else:
            print("Not saving data.")
    except PermissionError as e:
        print(f"[STDERR] Error opening file '{new_file_name}': {e}",
              file=sys.stderr)
        print("Data not saved.")
        return


if __name__ == '__main__':
    main()
