class Stack:
    def __init__(self, data=None):
        if data:
            self.data = data
        else:
            self.data = []

    def push(self, data):
        self.data.append(data)

    def pop(self):
        return self.data.pop(-1)

    def peek(self):
        return self.data[-1]

    def is_empty(self):
        return self.data == []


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

    def append_left(self, data):
        self.root.left = data.root if isinstance(BST(), type(data)) else Node(data)
    
    def append_right(self, data):
        self.root.right = data.root if isinstance(BST(), type(data)) else Node(data)

    def get_infix(self):
        return BST._get_infix(self.root)
    
    def _get_infix(node):
        if node:
            left = BST._get_infix(node.left)
            right = BST._get_infix(node.right)
            if not left:
                return f"{node.data}"
            else:
                return f"({left}{node.data}{right})"
        else:
            return ""

    def preorder(self):
        return BST._preorder(self.root)

    def _preorder(node):
        s = ""
        if not node:
            return ""
        else:
            s += node.data
            s += BST._preorder(node.left)
            s += BST._preorder(node.right)
        return s

    def printTree(self, node, level=0):
        if node:
            self.printTree(node.right, level + 1)
            print('     ' * level, node)
            self.printTree(node.left, level + 1)


def make_postfix_tree(postfix):
    postfix_stack = Stack()
    
    for char in postfix:
        if char in '+-*/':
            new_tree = BST()
            new_tree.append(char)
            new_tree.append_right(postfix_stack.pop())
            new_tree.append_left(postfix_stack.pop())
            postfix_stack.push(new_tree)
        else:
            postfix_stack.push(char)
    
    return postfix_stack.pop()


def main():
    postfix_str = input("Enter Postfix : ")

    postfix_tree = make_postfix_tree(postfix_str) 
    print("Tree :")
    postfix_tree.printTree(postfix_tree.root)
    print("--------------------------------------------------")
    print(f"Infix : {postfix_tree.get_infix()}")
    print(f"Prefix : {postfix_tree.preorder()}")

if __name__ == "__main__":
    main()
