class Queue:
    def __init__(self,items=None):
        if items == None:
            self.items = []
        else:
            self.items = items

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        return self.items.pop(0)

    def is_empty(self):
        return self.items == []

    def size(self):
        return len(self.items)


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
            if key < node.val:
                node.left = self._insert(node.left, key)
            else:
                node.right = self._insert(node.right, key)
        return node
 
    def breath_first_search(self, output: list):
        queue = Queue()
        queue.enqueue(self.root)
        output.append(self.root.val)
        while not queue.is_empty():
            n = queue.dequeue()
            if n.left:
                queue.enqueue(n.left)
                output.append(n.left.val)
            if n.right:
                queue.enqueue(n.right)
                output.append(n.right.val)

    def rev_post_order_search(self, output: list):
        BST._rev_post_order_search(self.root, output)
    
    def _rev_post_order_search(root, output: list):
        if root is not None:
            output.append(root.val)
            BST._rev_post_order_search(root.right, output)
            BST._rev_post_order_search(root.left, output)

    def __str__(self):
        return self._print_tree(self.root, 0)

    def _print_tree(self, node, level):
        if node is None:
            return ""
        result = self._print_tree(node.right, level + 1)
        result += " " * 4 * level + f"{node.val}\n"
        result += self._print_tree(node.left, level + 1)
        return result


def main():
    print("******BFS Pis-sa-dan******")
    tree = BST()

    for i in (int(x) for x in input("Enter numbers: ").split(' ')):
        tree.insert(i)

    bsd_output = []
    rev_output = []

    tree.breath_first_search(bsd_output)
    tree.rev_post_order_search(rev_output)

    print(str(tree))
    print(f"BFS: {bsd_output}")
    print(f"BFS Pid-Sa-Dan: {rev_output}")


if __name__ == "__main__":
    main()