from ch4_sq_string import SqString


def main():
    tracking_number = SqString(input())

    while True:
        try:
            line = input()
        except EOFError:
            break
        parts = line.split()
        if not parts:
            continue
        command = parts[0]
        if command == "END":
            break

        try:
            if command == "LEN":
                print(tracking_number.length())
            elif command == "AT":
                print(tracking_number.charAt(int(parts[1])))
            elif command == "SUB":
                begin, end = map(int, parts[1:])
                print(tracking_number.subString(begin, end))
        except IndexError:
            print("ERROR")


if __name__ == "__main__":
    main()
