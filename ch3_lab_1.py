class SqStack:
    def __init__(self, capacity):
        self.stackElem = [None] * capacity
        self.top = -1

    def push(self, item):
        if self.top + 1 == len(self.stackElem):
            return False
        self.top += 1
        self.stackElem[self.top] = item
        return True

    def pop(self):
        if self.top == -1:
            return None
        item = self.stackElem[self.top]
        self.stackElem[self.top] = None
        self.top -= 1
        return item


def main():
    plates = SqStack(3)
    while True:
        try:
            line = input()
        except EOFError:
            break
        command, *args = line.split()
        if command == "END":
            break
        if command == "ADD":
            if not plates.push(args[0]):
                print("FULL")
        elif command == "TAKE":
            plate = plates.pop()
            print("EMPTY" if plate is None else plate)


if __name__ == "__main__":
    main()
