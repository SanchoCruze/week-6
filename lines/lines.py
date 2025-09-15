import sys
import os

def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]

    if not filename.endswith(".py"):
        sys.exit("Not a Python file")
    if not os.path.exists(filename):
        sys.exit("File does not exist")

    count = 0
    try:
        with open(filename, "r") as file:
            for line in file:
                stripped = line.lstrip()
                if stripped == "" or stripped.isspace():
                    continue
                if stripped.startswith("#"):
                    continue
                count += 1

    except FileNotFoundError:
        sys.exit("File does not exist")

    print(count)


if __name__ == "__main__":
    main()
