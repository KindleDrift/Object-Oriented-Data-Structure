class AVLTree:
    class AVLNode:
        def __init__(self, data, left=None, right=None):
            self.data = data
            self.left = left
            self.right = right
            self.height = self.set_height()
            self.size = self.set_size()

        def __str__(self):
            return str(self.data)

        def set_height(self) -> int:
            left_height = self.get_height(self.left)
            right_height = self.get_height(self.right)
            self.height = 1 + max(left_height, right_height)
            return self.height

        def set_size(self) -> int:
            left_size = self.get_size(self.left)
            right_size = self.get_size(self.right)
            self.size = 1 + left_size + right_size
            return self.size

        def get_height(self, node):
            return -1 if not node else node.height

        def get_size(self, node):
            return 0 if not node else node.size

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
        root.set_size()
        new_root.set_height()
        new_root.set_size()

        return new_root

    def right_rotate(self, root):
        new_root = root.left
        root.left = new_root.right
        new_root.right = root

        root.set_height()
        root.set_size()
        new_root.set_height()
        new_root.set_size()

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
        root.set_size()
        return root

    def print_tree(self):
        self._print_tree(self.root)
        print()

    def _print_tree(self, node, level=0):
        if node is not None:
            self._print_tree(node.right, level + 1)
            print('     ' * level, node.size)
            self._print_tree(node.left, level + 1)

    def find_kth_value(self, kth):
        return self._find_kth_value(self.root, kth)

    def _find_kth_value(self, node, kth):
        if not node:
            return None

        left_size = node.left.size if node.left else 0

        if kth == left_size + 1:
            return node.data
        elif kth <= left_size:
            return self._find_kth_value(node.left, kth)
        else:
            return self._find_kth_value(node.right, kth - (left_size + 1))


def main():
    print("*** Simple but more ***")
    node_count, num_data, k_small = input("input  N node, Data, K small : ").split(',')

    avl_tree = AVLTree()
    
    for data in num_data.split(' '):
        avl_tree.add(int(data))

    print(avl_tree.find_kth_value(int(k_small)))
        

if __name__ == "__main__":
    main()