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


def infix2postfix(exp) :
    s = Stack()
    output = []
    precedence = {
        '*': 2,
        '/': 2,
        '+': 1,
        '-': 1,
        '(': 0
    }

    def is_operand(ch):
        return ch.isalnum()

    for token in exp:
        if is_operand(token):
            output.append(token)
        elif token == '(':
            s.push(token)
        elif token == ')':
            while not s.is_empty() and s.peek() != '(':
                output.append(s.pop())
            s.pop()
        else:
            while (not s.is_empty() and precedence[s.peek()] >= precedence[token]):
                output.append(s.pop())
            s.push(token)

    while not s.is_empty():
        output.append(s.pop())

    return ''.join(output)

        
def main():
    print(" ***Infix to Postfix***")
    token = input("Enter Infix expression : ")
    print("PostFix : ")
    print(infix2postfix(token))


if __name__ == "__main__":
    main()


# a-b-c-d
# ab-c-d-

# (((a-b)-c)-d)
# ab-c-d-

# (a-(b-(c-d)))
# abcd---

# a-b*c/d+e*f/g/h-i
# abc*d/-ef*g/h/+i-