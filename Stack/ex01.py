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


def main():
    print(" *** Stack implement by Python list***")
    ls = [e for e in input("Enter data to stack : ").split()]
    s = Stack()
    for e in ls:
        s.push(e)
    print(s.size(),"Data in stack : ",s.items)
    while not s.is_empty():
        s.pop()
    print(s.size(),"Data in stack : ",s.items)


if __name__ == "__main__":
    main()