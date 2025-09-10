class BST:
    class Node:
        def __init__(self, key):
            self.left = None
            self.right = None
            self.val = key

        def __repr__(self):
            return f"Node({self.val})"

    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return self.Node(key)
        else:
            if key == node.val:
                return node
            if key < node.val:
                node.left = self._insert(node.left, key)
            else:
                node.right = self._insert(node.right, key)
        return node

    def find_sum(self):
        return BST._find_sum(self.root)

    def _find_sum(node):
        if node is None:
            return 0
        return node.val + BST._find_sum(node.left) + BST._find_sum(node.right)

    def multiply_all_higher(self, threshold):
        BST._multiply_all_higher(self.root, threshold)

    def _multiply_all_higher(node, threshold):
        if node is not None:
            if node.val > threshold:
                node.val = node.val * threshold
            BST._multiply_all_higher(node.left, threshold)
            BST._multiply_all_higher(node.right, threshold)

    def __str__(self):
        return self._print_tree(self.root, 0)

    def _print_tree(self, node, level):
        if node is None:
            return ""
        result = self._print_tree(node.right, level + 1)
        result += " " * 5 * level + f" {node.val}\n"
        result += self._print_tree(node.left, level + 1)
        return result


def main():
    print("**Sum of tree**")
    tree = BST()

    numbers, threshold = input("Enter input : ").split('/')

    for i in numbers.split(' '):
        tree.insert(int(i))

    print("\nTree before:")
    print(str(tree), end='')
    print(f"Sum of all nodes = {tree.find_sum()}")

    tree.multiply_all_higher(int(threshold))
    print("\nTree after:")
    print(str(tree), end='')
    print(f"Sum of all nodes = {tree.find_sum()}")


if __name__ == "__main__":
    main()