from ch4_sq_string import SqString


def main():
    notice = SqString(input())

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
                index, fragment = parts[1].split(maxsplit=1)
                notice.insert(int(index), SqString(fragment))
            elif command == "DELETE":
                begin, end = map(int, parts[1].split())
                notice.delete(begin, end)
            elif command == "CONCAT":
                notice.concat(SqString(parts[1]))
            elif command == "PRINT":
                print(notice if notice.length() else "EMPTY")
            elif command == "LEN":
                print(notice.length())
        except IndexError:
            print("ERROR")


if __name__ == "__main__":
    main()
