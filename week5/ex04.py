class Node:
    def __init__(self, data=None, left=None, right=None):
        self.data = data
        self.left = left if isinstance(Node, type(left)) else None
        self.right = right if isinstance(Node, type(right)) else None

    def __str__(self):
        return str(self.data)


class BST:
    def __init__(self):
        self.root = None

    def append(self, data):
        self.root = BST._append(self.root, data)

    def _append(node, data):
        if not node:
            return Node(data)
        else:
            # if data == node.data:
            #     return node
            if data < node.data:
                node.left = BST._append(node.left, data)
            else:
                node.right = BST._append(node.right, data)
        return node
    
    def cut(self, data):
        self.root = BST._cut(self.root, data)

    def _cut(node, data):
        if not node:
            print("Not thing change")
            return node
        if data > node.data:
            node.right = BST._cut(node.right, data)
        elif data < node.data:
            node.left = BST._cut(node.left, data)
        else:
            if node.right:
                node.right = None
            elif node.left:
                node.left = None
            else:
                print("Not thing change")
            return node
        return node

    def find_min(node):
        while node.left:
            node = node.left
        return node
                    
    def preorder(self, node, stop):
        if node:
            if node.data <= stop:
                print(convert_to_ascii_val(node.data), end=' ')
            else:
                print(node.data, end=' ')
            self.preorder(node.left, stop)
            self.preorder(node.right, stop)

    def inorder(self, node, stop):
        if node:
            self.inorder(node.left, stop)
            if node.data <= stop:
                print(convert_to_ascii_val(node.data), end=' ')
            else:
                print(node.data, end=' ')
            self.inorder(node.right, stop)

    def postorder(self, node, stop):
        if node:
            self.postorder(node.left, stop)
            self.postorder(node.right, stop)
            if node.data <= stop:
                print(convert_to_ascii_val(node.data), end=' ')
            else:
                print(node.data, end=' ')
            
    def printMirrorTree(self, node, level=0):
        if node:
            self.printMirrorTree(node.left, level + 1)
            print('     ' * level, node)
            self.printMirrorTree(node.right, level + 1)

    def printTree(self, node, level=0):
        if node:
            self.printTree(node.right, level + 1)
            print('     ' * level, node)
            self.printTree(node.left, level + 1)


def convert_to_ascii_val(string):
    s = ''
    for char in string:
        s += str(ord(char))
    return s


def main():
    T = BST()
    print("What is this a plum tree")
    first, inp = input('Enter Input : ').split('/')
    first = first.split(' ')
    for i in first:
        T.append(i)
    print("FIrst look of this plum tree")
    T.printTree(T.root)
    print("********************************************")
    inp = inp.split(',')
    for i in inp:
        print(i)
        if i[:2] == "AP":
            T.append(i[3:])
            T.printTree(T.root)
        elif i[:2] == "CU":
            T.cut(i[3:])
            T.printTree(T.root)
        elif i[:2] == "CH":
            print('preorder  :',end=' ')
            T.preorder(T.root, i[3:])
            print('\ninorder   :',end=' ')
            T.inorder(T.root, i[3:])
            print('\npostorder :',end=' ')
            T.postorder(T.root, i[3:])
            print()
        elif i[:2] == "MI":
            T.printMirrorTree(T.root)
        print("********************************************")
    print("the last result")
    T.printTree(T.root)


if __name__ == "__main__":
    main()