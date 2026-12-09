from ch2_2_5_3 import Node

class LinkList:
    def __init__(self):
        self.head = Node()
        self.tail = self.head
        self.length = 0

    def append(self, value):
        self.tail.next = Node(value)
        self.tail = self.tail.next
        self.length += 1

    def remove(self, value):
        previous = self.head
        current = previous.next
        while current is not None:
            if current.data == value:
                previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                self.length -= 1
                return True
            previous = current
            current = current.next
        return False

    def show(self):
        numbers = []
        current = self.head.next
        while current is not None:
            numbers.append(str(current.data))
            current = current.next
        print(" ".join(numbers) if numbers else "EMPTY")

def main():
    members = LinkList()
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
        if command == "ADD":
            members.append(int(parts[1]))
        elif command == "DEL":
            if not members.remove(int(parts[1])):
                print("NOTFOUND")
        elif command == "SHOW":
            members.show()
        elif command == "LEN":
            print(members.length)

if __name__ == "__main__":
    main()
