class HashTable:
    def __init__(self, capacity, max_collision):
        self.capacity = capacity
        self.table = [None] * capacity
        self.size = 0
        self.max_collision = max_collision

    def hashing_function(self, data):
        return sum([ord(i) for i in data]) % self.capacity

    def add(self, key, value):
        index = self.hashing_function(key)
        initial_index = index
        collision_count = 0

        while collision_count != self.max_collision:
            if not self.table[index]:
                self.table[index] = Data(key, value)
                self.size += 1
                return
            else:
                collision_count += 1
                print(f"collision number {collision_count} at {index}")
                index = (initial_index + collision_count ** 2) % self.capacity
        
        print("Max of collisionChain")
                
    def is_full(self):
        return self.capacity == self.size

    def __str__(self):
        s = ""
        for i in range(self.capacity):
            s += f"#{i + 1}\t{self.table[i]}\n"
        return s
        

class Data:
    def __init__(self, key, value):
        self.key = key
        self.value = value

    def __str__(self):
        return "({0}, {1})".format(self.key, self.value)


def main():
    print(" ***** Fun with hashing *****")
    nums, datas = input("Enter Input : ").split('/')

    table_size, max_collision = nums.split(' ')

    hash_table = HashTable(int(table_size), int(max_collision))

    for data in datas.split(','):
        if not hash_table.is_full():
            key, value = data.split(' ')
            hash_table.add(key, value)
            print(hash_table, end="---------------------------\n")
        else:
            print("This table is full !!!!!!")
            break


if __name__ == "__main__":
    main()