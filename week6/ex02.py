class AVLTree:
    class AVLNode:
        def __init__(self, data, left=None, right=None):
            self.data = data
            self.left = left
            self.right = right
            self.height = self.set_height()

        def __str__(self):
            return str(self.data)

        def set_height(self) -> int:
            left_height = self.get_height(self.left)
            right_height = self.get_height(self.right)
            self.height = 1 + max(left_height, right_height)
            return self.height

        def get_height(self, node):
            return -1 if not node else node.height

        def balance_value(self):
            return self.get_height(self.left) - self.get_height(self.right)

    def __init__(self, root=None):
        self.root = root

    def add(self, data):
        self.root = self._add(self.root, data)

    def _add(self, root, data):
        if not root:
            return self.AVLNode(data)
        elif data < root.data:
            root.left = self._add(root.left, data)
        else:
            root.right = self._add(root.right, data)
        return self.rebalance(root)

    def left_rotate(self, root):
        new_root = root.right
        root.right = new_root.left
        new_root.left = root

        root.set_height()
        new_root.set_height()

        return new_root

    def right_rotate(self, root):
        new_root = root.left
        root.left = new_root.right
        new_root.right = root

        root.set_height()
        new_root.set_height()

        return new_root

    def rebalance(self, root):
        if not root:
            return root

        balance = root.balance_value()

        if balance > 1:
            if root.left and root.left.balance_value() < 0:
                root.left = self.left_rotate(root.left)
            root = self.right_rotate(root)
        elif balance < -1:
            if root.right and root.right.balance_value() > 0:
                root.right = self.right_rotate(root.right)
            root = self.left_rotate(root)

        root.set_height()
        return root

    def print_tree(self):
        self._print_tree(self.root)
        print()

    def _print_tree(self, node, level=0):
        if node is not None:
            self._print_tree(node.right, level + 1)
            print('    ' * level + str(node.data))
            self._print_tree(node.left, level + 1)


def check_same_tree(root_1, root_2):
    if not root_1 and not root_2:
        return True
    
    if not root_1 or not root_2:
        return False

    if root_1.data != root_2.data:
        return False

    return check_same_tree(root_1.left, root_2.left) and check_same_tree(root_1.right, root_2.right)


def main():
    Tree1 = AVLTree()
    Tree2 = AVLTree()

    Tree1_inp, Tree2_inp = (input("Enter Tree1/Tree2 : ")).split("/")
    Tree1_inp = Tree1_inp.split()
    Tree2_inp = Tree2_inp.split()

    for data in Tree1_inp:
        Tree1.add(int(data))

    for data in Tree2_inp:
        Tree2.add(int(data))

    print("Tree 1")    
    Tree1.print_tree()
    print("Tree 2")
    Tree2.print_tree()

    if check_same_tree(Tree1.root, Tree2.root):
        print("Same Tree")
    else:
        print("Different Tree")
        

if __name__ == "__main__":
    main()