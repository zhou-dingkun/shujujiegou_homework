from ch4_sq_string import SqString
def main():
    count = int(input())
    for i in range(count):
        first = SqString(input())
        second = SqString(input())
        print(first.compareTo(second))


if __name__ == "__main__":
    main()
