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


def play_hot_potato(players, times):
    queue = Queue(players)
    
    while queue.size() > 1:
        print(f"{queue.peek()} is the first player holding the potato")

        for i in range(times):
            player = queue.dequeue() 
            queue.enqueue(player)
            print(f"  Potato passed to: {queue.peek()}")
        
        print(f"Eliminated: {queue.dequeue()}. Remaining players: {queue.items}")

    return queue.dequeue() 
        

def main():
    print("*****Hot Potato Game*****")
    names, times = input("Enter Input: ").split('/')
    names = list(names.split(','))

    winner = play_hot_potato(names, int(times))
    print()
    print(f"The winner is: {winner}!")


if __name__ == "__main__":
    main()