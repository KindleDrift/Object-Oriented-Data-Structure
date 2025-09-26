class Stack:
    def __init__(self, items=None):
        if items == None:
            self.items = []
        else:
            self.items = items
    
    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[-1]

    def is_empty(self):
        return self.items == []

    def size(self):
        return len(self.items)

    def __str__(self):
        s = f"Stack of {self.size} items: "
        for element in self.items:
            s += f"{element} "
        return s


def traverse_forest(actions):
    stack = Stack()
    tree_views = []
    
    for action in actions:
        if action[0] == 'A':
            tree_height = int(action[2:])
            stack.push(tree_height)
        elif action[0] == 'B':
            memory = []
            tree_seen = 0
            highest_tree_size = 0
            for _ in range(stack.size()):
                tree_height = stack.pop()
                if tree_height > highest_tree_size:
                    tree_seen += 1
                    highest_tree_size = tree_height
                memory.append(tree_height)
            tree_views.append(tree_seen)
            memory.reverse()
            for tree in memory:
                stack.push(tree)
        elif action[0] == 'S':
            new_tree = []
            for i in range(stack.size()):
                tree_height = stack.pop()
                if tree_height % 2 == 0:
                    new_tree.append(tree_height - 1)
                else:
                    new_tree.append(tree_height + 2)
            for tree in reversed(new_tree):
                stack.push(tree)

    return tree_views


def main():
    actions = list(input("Enter Input : ").split(','))
    answers = traverse_forest(actions)
    for answer in answers:
        print(answer)


if __name__ == "__main__":
    main()


# A 4,A 3,B,A 5,A 8,B
# 2
# 1

# Enter Input : A 4,A 3,B,S,B,A 5,A 8,B
# 2
# 1
# 1

# Enter Input : A 4,A 3,B,S,B,A 5,A 8,B,S,B
# 2
# 1
# 1
# 1

# Enter Input : A 4,A 3,B,S,B,A 5,A 6,B,S,B
# 2
# 1
# 1
# 2

# Enter Input : S,S,S,B,B,A 6,S,S,S,S,S,S,S,S,B
# 0
# 0
# 1

# Enter Input : A 10,A 9,A 8,A 7,B,S,B,A 7,A 1,B,A 50,A 31,S,S,S,S,B
# 4
# 2
# 4
# 2

# Enter Input : A 5,A 4,B,S,S,A 4,B
# 2
# 3

# Enter Input : A 3,A 4,B,S,S,S,S,S,B
# 1
# 2