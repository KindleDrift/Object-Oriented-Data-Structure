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

    def peek(self):
        return self.items[0]

    def is_empty(self):
        return self.items == []

    def size(self):
        return len(self.items)

    def __str__(self):
        return str(self.items)


def shuffle_card(initial_deck, actions):
    for action in actions:
        shuffle_count = int(action[2:])
        if shuffle_count == 0:
            print('\n-------------------- Invalid Number ------------------')
        elif action[0] == 'O':
            overhand_shuffle(initial_deck, shuffle_count)
            print_pretty_formatting(initial_deck)
        elif action[0] == 'H':
            if shuffle_count > 5:
                print('\n-------------------- Invalid Number ------------------')
            else:
                hindu_shuffle(initial_deck, shuffle_count)
                print_pretty_formatting(initial_deck)
        elif action[0] == 'R':
            print('\n------------------- Riffle Shuffle -------------------')
            for _ in range(shuffle_count):
                riffle_shuffle(initial_deck)
                print_pretty_formatting(initial_deck)


def overhand_shuffle(initial_deck: Queue, count):
    stack = Stack()
    for _ in range(count):
        current_card = initial_deck.dequeue()
        stack.push(current_card)

    for _ in range(stack.size()):
        current_card = stack.pop()
        initial_deck.enqueue(current_card)

    print('\n--------------- Reverse Overhand Shuffle -------------')


def hindu_shuffle(initial_deck: Queue, count):
    initial_stack = Stack()
    # Change to stack
    for i in range(initial_deck.size()):
        initial_stack.push(initial_deck.dequeue())
    # Group n n-1 ...
    for i in range(count, 0, -1):
        stack = Stack()
        for j in range(i):
            if initial_stack.size() > 0:
                current_card = initial_stack.pop()
                stack.push(current_card)
        for card_idx in range(stack.size()):
            current_card = stack.pop()
            initial_deck.enqueue(current_card)

    rev_stack = Stack()
    for i in range(initial_stack.size()):
        rev_stack.push(initial_stack.pop())

    for i in range(rev_stack.size()):
        current_card = rev_stack.pop()
        initial_deck.enqueue(current_card)

    print('\n-------------- Decreasing Hindu Shuffle --------------')


def riffle_shuffle(initial_deck: Queue):
    another_queue = Queue()
    for _ in range(7):
        another_queue.enqueue(initial_deck.dequeue())
    
    for i in range(13):
        if i % 2 == 0:
            initial_deck.enqueue(another_queue.dequeue())
        else:
            initial_deck.enqueue(initial_deck.dequeue())


def print_pretty_formatting(deck: Queue):
    s = "|"
    for _ in range(deck.size()):
        current_card = deck.dequeue()
        deck.enqueue(current_card)
        s += f' {current_card} |'

    print(s)
        


def main():
    original_deck = Queue(['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A'])

    shuffle_actions = list(input("Enter Commands: ").split(','))

    for idx in range(len(shuffle_actions)):
        shuffle_actions[idx] = shuffle_actions[idx].strip()

    print('\n-------------------- Original Deck -------------------')
    print('| 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | J | Q | K | A |')

    shuffle_card(original_deck, shuffle_actions)

if __name__ == "__main__":
    main()