def find_index(sorted_list, key):
    low = 0
    high = len(sorted_list) - 1

    if (key < sorted_list[low]):
        return -1
    if (key > sorted_list[high]):
        return 999

    while (low <= high):
        mid = (low + high) // 2
        if (key > sorted_list[mid]):
            low = mid + 1
        elif (key < sorted_list[mid]):
            high = mid - 1
        else:
            return float(mid)
    return (low - high) * 0.5 + high


def get_percentile(sorted_list, index):
    if index == -1:
        return 0
    if index == 999 or index == len(sorted_list) - 1:
        return 100
    return (index + 1) * 100 / len(sorted_list)


def main():
    nums, to_find = input("Enter Input : ").split('/')

    nums = list(map(float, nums.strip().split(' ')))
    to_find = float(to_find)

    index = find_index(nums, to_find)
    percentile = get_percentile(nums, index)
    print(f"\nindex      :   {index}")
    print(f"percentile :   {percentile}")


if __name__ == "__main__":
    main()