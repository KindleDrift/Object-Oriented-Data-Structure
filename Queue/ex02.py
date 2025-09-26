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
        return ', '.join(self.items)


def create_group(group_size, colors):
    queue = Queue()
    
    for color in colors:
        queue.enqueue(color)

    group_count = 0
    rejected_group = Queue()
    while queue.size() >= group_size:
        group = Queue()
        while group.size() != group_size:
            current_color = queue.dequeue()
            if group.size() == 0 or valid_color(current_color, group):
                group.enqueue(current_color)
            else:
                rejected_group.enqueue(current_color)
        group_count += 1
        print(f"Group {group_count} : {str(group)}")

    for _ in range(queue.size()):
        rejected_group.enqueue(queue.dequeue())

    print(f"Rejected : {None if rejected_group.is_empty() else str(rejected_group)}")


def valid_color(color, current_group):
    has_green = has_pink = has_blue = has_yellow = has_red = False 

    current_group.enqueue(color)
    size = current_group.size()
    for i in range(size):
        current_color = current_group.dequeue()
        if current_color == "Green":
            has_green = True
        elif current_color == "Pink":
            has_pink = True
        elif current_color == "Blue":
            has_blue = True
        elif current_color == "Yellow":
            has_yellow = True
        elif current_color == "Red":
            has_red = True
        if i != size - 1:
            current_group.enqueue(current_color)

    if has_green and has_pink and not has_blue:
        return False
    if has_blue and has_yellow and not has_red:
        return False
    return True


def main():
    print("***Make a group***")
    group_size, color_str = input("Enter input : ").split(',')

    create_group(int(group_size), list(color_str.strip().split(' ')))


if __name__ == "__main__":
    main()