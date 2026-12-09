from ch5_lab_1 import BTree

def count_nodes(node):
    if node is None:
        return 0, 0, 0
    if node.lchild is None and node.rchild is None:
        return 1, 1, 1

    left_count, left_leaves, left_height = count_nodes(node.lchild)
    right_count, right_leaves, right_height = count_nodes(node.rchild)
    return (
        left_count + right_count + 1,
        left_leaves + right_leaves,
        max(left_height, right_height) + 1,
    )

def main():
    tree = BTree(input().split())
    count, leaves, height = count_nodes(tree.root)
    print(count)
    print(leaves)
    print(height)

if __name__ == "__main__":
    main()
