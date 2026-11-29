class SqQueue:
    def __init__(self, capacity):
        self.queueElem = [None] * capacity
        self.front = 0
        self.rear = 0

    def offer(self, item):
        # rear 始终指向下一个写入位置，已经使用的位置不再写入。
        if self.rear == len(self.queueElem):
            return False
        self.queueElem[self.rear] = item
        self.rear += 1
        return True

    def poll(self):
        if self.front == self.rear:
            return None
        item = self.queueElem[self.front]
        self.queueElem[self.front] = None
        self.front += 1
        return item


def main():
    tasks = SqQueue(3)
    while True:
        try:
            line = input()
        except EOFError:
            break
        command, *args = line.split()
        if command == "END":
            break
        if command == "ADD":
            if not tasks.offer(args[0]):
                print("FULL")
        elif command == "PRINT":
            task = tasks.poll()
            print("EMPTY" if task is None else task)


if __name__ == "__main__":
    main()
