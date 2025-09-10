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
        if self.head:
            node = self.head
            ans = str(node)
            node = node.next
            while node:
                ans += f" {str(node)}"
                node = node.next
            return ans
        else:
            return "Empty"


def initialize_ant(list, worker_count, army_count):
    for i in range(worker_count):
        list.append(f'W{i + 1}')
    for i in range(army_count):
        list.append(f'A{i + 1}')


def perform_action(list, action):
    act = action[0]

    if act == 'C':
        food_req = int(action[2:])
        if carry_action(list, food_req) == 1:
            return 1 # Not Enough food
    elif act == 'F':
        enemy_hp = int(action[2:])
        if fight_action(list, enemy_hp) == 1:
            return 2 # Lose
    elif act == 'W':
        worker_count = int(action[2:])
        initialize_ant(list, worker_count, 0)
    elif act == 'A':
        army_count = int(action[2:])
        initialize_ant(list, 0, army_count)
    elif act == 'S':
        print_remaining_ant(list)


def carry_action(list, food_count):
    s = ''
    prev_node, node = None, list.head
    while node and food_count > 0:
        ant = node.item
        if ant[0] == 'W':
            s += f"{ant} "
            food_count -= 2
            if prev_node:
                prev_node.next = node.next
            else:
                list.head = node.next
        node = node.next

    prev_node, node = None, list.head
    while node and food_count > 0:
        ant = node.item
        if ant[0] == 'A':
            s += f"{ant} "
            food_count -= 5
            if prev_node:
                prev_node.next = node.next
            else:
                list.head = node.next
        node = node.next

    print(f"Food carrying mission : {s if s else 'Empty'}")
    if food_count <= 0:
        return 0
    else:
        print("The food load is incomplete!")
        return 1


def fight_action(list, health_point):
    s = ''
    prev_node, node = None, list.head
    while node and health_point > 0:
        ant = node.item
        if ant[0] == 'A':
            s += f"{ant} "
            health_point -= 10
            if prev_node:
                prev_node.next = node.next
            else:
                list.head = node.next
        node = node.next

    prev_node, node = None, list.head
    while node and health_point > 0:
        ant = node.item
        if ant[0] == 'W':
            s += f"{ant} "
            health_point -= 5
            if prev_node:
                prev_node.next = node.next
            else:
                list.head = node.next
        node = node.next

    print(f"Attack mission : {s if s else 'Empty'}")
    if health_point <= 0:
        return 0
    else:
        return 1


def print_remaining_ant(list):
    army = ''
    worker = ''

    node = list.head
    while node:
        ant = node.item
        if ant[0] == 'W':
            worker += f"{ant} "
        elif ant[0] == 'A':
            army += f"{ant} "
        node = node.next

    print(f"-> Remaining worker ants: {worker if worker else 'Empty'}")
    print(f"-> Remaining soldier ants: {army if army else 'Empty'}")    


def main():
    print("***This colony is our home***")
    ant_count, actions = input("Enter input : ").split('/') # 2 2/C 5,F 10,S,W 1,A 1,S

    worker_ant_count, army_ant_count = ant_count.split(' ')

    ant_list = List()
    initialize_ant(ant_list, int(worker_ant_count), int(army_ant_count))
    print(f"Current Ant List: {str(ant_list)}\n")

    queen_angry_count = 0
    for action in actions.split(','):
        ret_status = perform_action(ant_list, action)
        if ret_status == 1:
            queen_angry_count += 1
            print("Queen is angry! ! !")
            if queen_angry_count == 3:
                print("**The queen is furious! The ant colony has been destroyed**")
                break
        elif ret_status == 2:
            print("Ant nest has fallen!")
            break


if __name__ == "__main__":
    main()
