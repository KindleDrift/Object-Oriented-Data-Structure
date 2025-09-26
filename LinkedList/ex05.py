class Node:
    def __init__(self, item, next = None):
        self.item = item
        if next is None:
            self.next = None
        else:
            self.next = next

    def __str__(self):
        return str(self.item)


class List:
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, item):
        new_node = Node(item)
        if self.head == None:
            self.head = new_node
        else:
            list_head = self.head
            while list_head.next != None:
                list_head = list_head.next
            list_head.next = new_node
        self.size += 1

    def __str__(self):
        node = self.head
        ans = str(node)
        node = node.next
        while node:
            ans += f" → {str(node)}"
            node = node.next
        return ans


def reverse_list(node, size):
    for i in range(size - 1, 0, -1):
        current_pointer = node
        prev_pointer = None

        for j in range(i):
            next_pointer = current_pointer.next
            next_address = next_pointer.next
            next_pointer.next = current_pointer
            current_pointer.next = next_address
            
            if j != 0:
                prev_pointer.next = next_pointer
                prev_pointer = prev_pointer.next
            else:
                node = next_pointer
                prev_pointer = node


def adjust_form(linked_list, repeat):
    current = linked_list.head
    prev_tail = None
    reverse = True

    while current:
        segment_head = current
        tail = current
        count = 1

        while count < repeat and tail.next:
            tail = tail.next
            count += 1

        next_segment = tail.next

        if reverse:
            reverse_list(segment_head, count)
            if prev_tail:
                prev_tail.next = tail
            else:
                linked_list.head = tail
            prev_tail = segment_head
        else:
            if prev_tail:
                prev_tail.next = segment_head
            prev_tail = tail

        prev_tail.next = next_segment
        current = next_segment
        reverse = not reverse


def main():
    print(" *** Ant Army ***")
    numbers, count = input("Input : ").split(',')
    numbers = tuple(numbers.split(' '))
    initial_list = List()

    for number in numbers:
        initial_list.append(number)

    print(f"Before : {str(initial_list)}")
    adjust_form(initial_list, int(count))
    print(f"After : {str(initial_list)}")


if __name__ == "__main__":
    main()
