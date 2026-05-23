def secure_archive(file_name: str, action: str = "read",
                   content: str = "") -> tuple[bool, str]:
    try:
        if action == "read":
            with open(file_name, "r") as file:
                texte = file.read()
                return (True, texte)
        elif action == "write":
            with open(file_name, "w") as file:
                file.write(content)
                return (True, 'Content successfully written to file')
    except (FileNotFoundError, PermissionError) as e:
        return (False, f"{e}")

    return (False, "")


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("denide.txt"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    succes, text = secure_archive("new.txt")
    print((succes, text))

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive("new_text.txt", "write", text))


if __name__ == "__main__":
    main()
