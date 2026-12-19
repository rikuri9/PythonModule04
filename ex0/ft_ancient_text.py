import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    file_name: str = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{file_name}'")
    try:
        archive: typing.IO[str] = open(file_name)
        try:
            content = archive.read()
            print("---")
            print(content)
            print("---")
        except (OSError, UnicodeError) as e:
            print(f"Error reading file '{file_name}': {e}")
        finally:
            archive.close()
            print(f"File '{file_name}' closed.")
    except OSError as e:
        print(f"Error opening file '{file_name}': {e}")


if __name__ == "__main__":
    main()
