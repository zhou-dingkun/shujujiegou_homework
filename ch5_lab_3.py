from ch5_lab_1 import BTree

def level_order(root):
    if root is None:
        print("EMPTY")
        print(0)
        return

    queue = [root]
    front = 0
    result = []
    width = 0
    while front < len(queue):
        level_end = len(queue)
        width = max(width, level_end - front)
        while front < level_end:
            node = queue[front]
            front += 1
            result.append(node.data)
            if node.lchild is not None:
                queue.append(node.lchild)
            if node.rchild is not None:
                queue.append(node.rchild)
    print("".join(result))
    print(width)

def main():
    tree = BTree(input().split())
    level_order(tree.root)

if __name__ == "__main__":
    main()
