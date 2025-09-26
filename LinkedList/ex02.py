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
        self.tail = self.head
        self.size = 0

    def append(self, item):
        new_node = Node(item)
        if self.head == None:
            self.head = new_node
            self.tail = self.head
        else:
            list_head = self.head
            while list_head.next != None:
                list_head = list_head.next
            list_head.next = new_node
            self.tail = new_node
        self.size += 1

    def __str__(self):
        ans = []
        node = self.head
        while node:
            ans.append(str(node))
            node = node.next
        return '->'.join(ans)


def bubble_sort(linked_list):
    if linked_list.head is None:
        return

    end = None

    while end != linked_list.head:
        prev = None
        current = linked_list.head
        while current.next != end:
            nxt = current.next
            if current.item > nxt.item:
                print(f"\nSwapping {current.item} and {nxt.item}")

                if prev:
                    prev.next = nxt
                else:
                    linked_list.head = nxt

                current.next = nxt.next
                nxt.next = current

                prev = nxt

                print(f"List: {linked_list}")
            else:
                prev = current
                current = current.next
        end = current


def main():
    print("*****Bubble Sort Linked List*****")
    numbers = list(input("Enter Input: ").split(','))
    initial_list = List()

    for number in numbers:
        initial_list.append(int(number))

    print(f"Input List: {str(initial_list)}")
    print("_______________________________________")
    bubble_sort(initial_list)
    print("_______________________________________")
    print(f"Sorted List: {str(initial_list)}")


if __name__ == "__main__":
    main()
