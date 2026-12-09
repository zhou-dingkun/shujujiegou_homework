class SqList:
    def __init__(self):
        self.elem = []
        self.length = 0

    def append(self, value):
        self.elem.append(value)
        self.length += 1

    def get(self, index):
        if not 0 <= index < self.length:
            raise IndexError(index)
        return self.elem[index]

    def find(self, value):
        for index, item in enumerate(self.elem):
            if item == value:
                return index
        return -1

    def delete(self, index):
        if not 0 <= index < self.length:
            raise IndexError(index)
        del self.elem[index]
        self.length -= 1

def main():
    seats = SqList()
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
            if command == "APPEND":
                seats.append(int(parts[1]))
            elif command == "LEN":
                print(seats.length)
            elif command == "GET":
                print(seats.get(int(parts[1])))
            elif command == "FIND":
                print(seats.find(int(parts[1])))
            elif command == "DELETE":
                seats.delete(int(parts[1]))
        except IndexError:
            print("ERROR")

if __name__ == "__main__":
    main()
