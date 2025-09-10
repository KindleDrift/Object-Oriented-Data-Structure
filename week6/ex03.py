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
            print('     ' * level, str(node.data))
            self._print_tree(node.left, level + 1)

    def get_max_sum_path(self):
        if not self.root:
            return ""
        path_str, path_sum = self._get_max_sum_path(self.root)
        return f"{path_str} = {path_sum}"

    def _get_max_sum_path(self, node):
        if not node.left and not node.right:
            return f"{node.data}", node.data

        if node.right and not node.left:
            right_str, right_sum = self._get_max_sum_path(node.right)
            return f"{node.data} + {right_str}", node.data + right_sum

        if node.left and not node.right:
            left_str, left_sum = self._get_max_sum_path(node.left)
            return f"{node.data} + {left_str}", node.data + left_sum

        left_str, left_sum = self._get_max_sum_path(node.left)
        right_str, right_sum = self._get_max_sum_path(node.right)

        if right_sum >= left_sum:
            return f"{node.data} + {right_str}", node.data + right_sum
        else:
            return f"{node.data} + {left_str}", node.data + left_sum
        

def main():
    avl_tree = AVLTree()

    input_num = input("Enter tree nodes: ")

    for data in input_num.split(' '):
        avl_tree.add(int(data))

    avl_tree.print_tree()
    print("Path with maximum sum:", avl_tree.get_max_sum_path())


if __name__ == "__main__":
    main()