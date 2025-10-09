class HashTable:
    def __init__(self, capacity, max_collision, threshold):
        self.capacity = capacity
        self.table = [None] * self.capacity
        self.size = 0
        self.max_collision = max_collision
        self.threshold = threshold
        self.data_order = []

    def rehash(self):
        old_list = self.data_order.copy()
        self.capacity = get_next_prime(self.capacity * 2)
        self.table = [None] * self.capacity
        self.data_order = []

        self.size = 0

        for data in old_list:
            self.add(data)

    def hashing_function(self, data):
        return data % self.capacity

    def add(self, key):
        if ((self.size + 1) / self.capacity) * 100 >= self.threshold:
            print("****** Data over threshold - Rehash !!! ******")
            self.rehash()
        index = self.hashing_function(key)
        initial_index = index
        collision_count = 0

        while collision_count != self.max_collision:
            if not self.table[index]:
                self.table[index] = key
                self.size += 1
                self.data_order.append(key)
                return
            else:
                collision_count += 1
                print(f"collision number {collision_count} at {index}")
                index = (initial_index + collision_count ** 2) % self.capacity
        
        print("****** Max collision - Rehash !!! ******")
        self.rehash()
        self.add(key)
                
    def is_full(self):
        return self.capacity == self.size

    def __str__(self):
        s = ""
        for i in range(self.capacity):
            s += f"#{i + 1}\t{self.table[i]}\n"
        return s


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def get_next_prime(num):
    next_num = num + 1
    while True:
        if is_prime(next_num):
            return next_num
        next_num += 1


def main():
    print(" ***** Rehashing *****")
    nums, datas = input("Enter Input : ").split('/')

    table_size, max_collision, threshold = nums.split(' ')

    hash_table = HashTable(int(table_size), int(max_collision), int(threshold))


    print("Initial Table :")
    print(hash_table, end="----------------------------------------\n")
    for data in datas.split(' '):
        print(f"Add : {data}")
        if not hash_table.is_full():
            hash_table.add(int(data))
            print(hash_table, end="----------------------------------------\n")
        else:
            print("This table is full !!!!!!")
            break


if __name__ == "__main__":
    main()