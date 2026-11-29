from ch4_sq_string import SqString


def main():
    text = SqString(input())

    while True:
        try:
            line = input()
        except EOFError:
            break
        parts = line.split(maxsplit=1)
        if not parts:
            continue
        command = parts[0]
        if command == "END":
            break

        try:
            if command == "INSERT":
                index, insert_string = parts[1].split(maxsplit=1)
                text.insert(int(index), SqString(insert_string))
            elif command == "DELETE":
                begin, end = map(int, parts[1].split())
                text.delete(begin, end)
            elif command == "CONCAT":
                text.concat(SqString(parts[1]))
            elif command == "PRINT":
                print(text if text.length() else "EMPTY")
            elif command == "LEN":
                print(text.length())
        except IndexError:
            print("ERROR")


if __name__ == "__main__":
    main()
