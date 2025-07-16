def main():
    numbers = [int(x) for x in input("Enter Your List : ").split()]
    if len(numbers) < 3:
        print("Array Input Length Must More Than 2")
    else:
        print(get_sum_zero(numbers))


def get_sum_zero(numbers_list):
    numbers_list.sort()
    result = []
    for i in range(len(numbers_list) - 2):
        if i != 0 and numbers_list[i] == numbers_list[i - 1]:
            continue
        j, k = i + 1, len(numbers_list) - 1
        while j < k:
            sum = numbers_list[i] + numbers_list[j] + numbers_list[k]
            if sum == 0:
                result.append([numbers_list[i], numbers_list[j], numbers_list[k]])
                j += 1
                k -= 1
                while j < k and numbers_list[j] == numbers_list[j - 1]:
                    j += 1
                while j < k and numbers_list[k] == numbers_list[k + 1]:
                    k -= 1
            elif sum > 0:
                k -= 1
            else:
                j += 1
    return result


if __name__ == "__main__":
    main()