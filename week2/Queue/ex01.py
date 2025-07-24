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


def print_queue_action(actions):
    queue = Queue()

    for action in actions:
        if action[0] == 'E':
            number = action[2:]
            index = queue.size()
            queue.enqueue(number) 
            print(f"Add {number} index is {index}")
        elif action[0] == 'D':
            if queue.size() > 0:
                number = queue.dequeue()
                index = queue.size()
                print(f"Pop {number} size in queue is {index}")
            else:
                print(-1)

    if not queue.is_empty():
        print(f"Number in Queue is :  {queue.items}")
    else:
        print("Empty")


def main():
    actions = list(input("Enter Input : ").split(','))
    print_queue_action(actions)


if __name__ == "__main__":
    main()
