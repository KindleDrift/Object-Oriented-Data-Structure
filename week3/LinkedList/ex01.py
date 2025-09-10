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

    def delete_index(self, index):
        current_node = self.head
        current_index = 0
        while current_node != None and current_node.next != None:
            if current_index == index:
                next_node = current_node.next
                current_node.next = next_node.next
                current_node = next_node

    def is_in(self, value_to_check):
        current_node = self.head
        while current_node != None:
            if current_node.item == value_to_check:
                return True
            current_node.next
        return False

    def __str__(self):
        s = ''
        current_node = self.head
        while current_node != None:
            s += f"{current_node.item} "
            current_node = current_node.next
        return s


def remove_duplicate_char(linked_list):
    dupe_count = 0
    current_node = linked_list.head
    while current_node:
        ref_node = current_node
        while ref_node.next:
            if ref_node.next.item == current_node.item:
                dupe_count += 1
                linked_list.size -= 1
                ref_node.next = ref_node.next.next
            else:
                ref_node = ref_node.next
        
        current_node = current_node.next

    return dupe_count


def main():
    numbers = tuple(input("Enter Input : ").split(' '))
    initial_list = List()

    for number in numbers:
        initial_list.append(number)

    print(f"Linked list now is {str(initial_list)}")
    print(f"there are {remove_duplicate_char(initial_list)} duplicates that been remove")
    print(f"Remove duplicates Linked list {str(initial_list)}")


if __name__ == "__main__":
    main()