from ch2_lab_1 import SqList

def read_list():
    length = int(input())
    numbers = input().split()
    result = SqList()
    for index in range(length):
        result.append(int(numbers[index]))
    return result

def merge(first, second):
    result = SqList()
    i = j = 0
    while i < first.length and j < second.length:
        if first.get(i) <= second.get(j):
            result.append(first.get(i))
            i += 1
        else:
            result.append(second.get(j))
            j += 1

    while i < first.length:
        result.append(first.get(i))
        i += 1
    while j < second.length:
        result.append(second.get(j))
        j += 1
    return result

def main():
    first = read_list()
    second = read_list()
    result = merge(first, second)
    if result.length:
        numbers = []
        for value in result.elem:
            numbers.append(str(value))
        print(" ".join(numbers))
    else:
        print("EMPTY")

if __name__ == "__main__":
    main()
