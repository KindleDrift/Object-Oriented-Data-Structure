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
        s = []
        for index in range(self.size()):
            s.append((self.items)[index].items)
        return f"Queue state: {s}"


def queue_action(actions):
    main_queue = Queue()

    for action in actions:
        if action[0:2] == 'en':
            user_no = action[3:]
            print(f"Enqueued: {user_no}")

            org_exist = False
            for sub_queue in range(main_queue.size()):
                current_sub_queue = main_queue.dequeue()
                if user_no[0] == str(current_sub_queue.peek())[0]:
                    current_sub_queue.enqueue(int(user_no))
                    org_exist = True
                main_queue.enqueue(current_sub_queue)
            
            if not org_exist:
                new_queue = Queue([int(user_no)])
                main_queue.enqueue(new_queue)

            print(str(main_queue))

        elif action[0:2] == 'de':
            if main_queue.is_empty():
                print("Queue is empty")
            else:
                user_no = str(main_queue.peek().dequeue())
                if main_queue.peek().is_empty():
                    main_queue.dequeue()
                print(f"Dequeued: {user_no}")
                print(str(main_queue))


def main():
    print(" ***Queue of Queue of Queue of ...*** ")
    actions = list(input("Enter Input : ").split(','))

    queue_action(actions)


if __name__ == "__main__":
    main()
