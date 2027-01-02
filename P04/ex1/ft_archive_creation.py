import sys


def archive_recovery() -> None:
    print("=== Cyber Archives Recovery ===")
    file_name = sys.argv[1]
    try:
        print(f"Accessing file {file_name!r}")
        f = open(file_name)
    except OSError as e:
        print(f"Error opening file {file_name!r}: {e}")
    else:
        content = f.read()
        print("---\n\n" + content, end="\n\n---\n")
        f.close()
        print(f"File {file_name!r} closed.")
        content = transform_data(file_name)
        save_to_file(content)


def transform_data(file_name: str) -> str:
    print("\nTransform data:")
    f = open(file_name)
    content = ""
    print("---\n")
    for line in f.read().splitlines():
        print(line + "#")
        content += line + "#\n"
    print("\n\n---")
    f.close()
    return (content)


def save_to_file(content: str) -> None:
    new_file_name = input("Enter new file name (or empty): ")
    f = open(new_file_name, "w")
    print(f"Saving data to {new_file_name!r}")
    f.write(content)
    f.close()
    print(f"Data saved in file {new_file_name!r}\n")


if __name__ == "__main__":
    if (len(sys.argv)) == 1:
        print("Usage: ft_ancient_text.py <file>")
    else:
        archive_recovery()