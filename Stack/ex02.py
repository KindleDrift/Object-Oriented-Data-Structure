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


def parenthesis_match(string: str):
    open_parenthesis = "([{"
    close_parenthesis = ")]}"
    stack = Stack()
    char = None
    errno = 0

    for c in string:
        if c in open_parenthesis:
            stack.push(c)
        elif c in close_parenthesis:
            if stack.size() > 0:
                if not match(stack.pop(), c):
                    errno, char = 1, c # Non Matching Parenthesis
                    break
            else:
                errno, char = 2, c # Too much Closing
                break
    
    if stack.size() > 0 and errno == 0:
        errno = 3 # Too much Opening
    
    return errno, char, stack


def match(open, close):
    matching = {
        "(": ")",
        "[": "]",
        "{": "}"
    }
    return matching.get(open, None) == close


def main():
    parenthesis_str = input("Enter expresion : ")
    errno, char, stack = parenthesis_match(parenthesis_str)

    if errno == 1:
        print(parenthesis_str, 'Unmatch open-close ')
    elif errno == 2:
        print(parenthesis_str, 'close paren excess')
    elif errno == 3:
        print(parenthesis_str, 'open paren excess  ', stack.size(), ': ', end='')
        for element in stack.items:
            print(element, sep=' ', end='')
        print()
    else:
        print(parenthesis_str, 'MATCH')


if __name__ == "__main__":
    main()
