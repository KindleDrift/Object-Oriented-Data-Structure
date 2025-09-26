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
            ans += f" -> {str(node)}"
            node = node.next
        return ans


def reverse_list(linked_list):
    print("Process")
    for i in range(linked_list.size - 1, 0, -1):
        current_pointer = linked_list.head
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
                linked_list.head = next_pointer
                prev_pointer = linked_list.head

            print(str(linked_list))


def main():
    numbers = tuple(input("input : ").split(' '))
    initial_list = List()

    for number in numbers:
        initial_list.append(number)

    print(f"Original\n{str(initial_list)}\n")
    reverse_list(initial_list)
    print(f"\nReverse\n{str(initial_list)}")
        


if __name__ == "__main__":
    main()
