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


def postFixeval(st):
    s = Stack()
    
    for token in st:
        if token.isdigit() or (token[0] == '-' and token[1:].isdigit()):
            s.push(int(token))
            continue
        b = s.pop()
        a = s.pop()
        if token == '+':
            s.push(a + b)
        elif token == '-':
            s.push(a - b)
        elif token == '*':
            s.push(a * b)
        elif token == '/':
            s.push(a / b)
        else:
            print(f"Unknown operator: {token}")
            break

    return s.pop()

            
def main():
    print(" ***Postfix expression calcuation***")
    token = list(input("Enter Postfix expression : ").split())
    print("Answer : ",'{:.2f}'.format(postFixeval(token)))


if __name__ == "__main__":
    main()
