class BTNode:
    def __init__(self, data):
        self.data = data
        self.lchild = None
        self.rchild = None

class BTree:
    def __init__(self, preorder):
        self.root = self._build(iter(preorder))

    def _build(self, tokens):
        value = next(tokens)
        if value == "#":
            return None
        node = BTNode(value)
        node.lchild = self._build(tokens)
        node.rchild = self._build(tokens)
        return node

def traverse(node, preorder, inorder, postorder):
    if node is None:
        return
    preorder.append(node.data)
    traverse(node.lchild, preorder, inorder, postorder)
    inorder.append(node.data)
    traverse(node.rchild, preorder, inorder, postorder)
    postorder.append(node.data)

def main():
    tree = BTree(input().split())
    preorder = []
    inorder = []
    postorder = []
    traverse(tree.root, preorder, inorder, postorder)
    print("".join(preorder))
    print("".join(inorder))
    print("".join(postorder))

if __name__ == "__main__":
    main()
