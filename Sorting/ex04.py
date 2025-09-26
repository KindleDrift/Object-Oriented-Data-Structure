def merge_sort(num_list, left, right):
    def merge(num_list, left, center, right):
        start = left
        left_center = center - 1
        result = []
        while left <= left_center and center <= right:
            if num_list[left] < num_list[center]:
                result.append(num_list[left])
                left += 1
            else:
                result.append(num_list[center])
                center += 1
        while left <= left_center:
            result.append(num_list[left])
            left += 1
        while center <= right:
            result.append(num_list[center])
            center += 1
        
        for res in result:
            num_list[start] = res
            start += 1
            if start > right:
                break

    if (left < right):
        center = (left + right) // 2
        merge_sort(num_list, left, center)
        merge_sort(num_list, center + 1, right)
        merge(num_list, left, center + 1, right)


def main():
    initial_list = [int(num) for num in input("Enter Input : ").split()]
    length = len(initial_list)
 
    new_list = []
    for i in range(1, length + 1):
        new_list.append(initial_list[i - 1])
        merge_sort(new_list, 0, i - 1)
        if i % 2 == 0:
            mid = i // 2
            median = (new_list[mid - 1] + new_list[mid]) / 2
        else:
            median = new_list[((i + 1) // 2) - 1] / 1
        print(f"list = {initial_list[:i]} : median = {median}")
    

if __name__ == "__main__":
    main()