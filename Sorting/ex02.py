def sort_by_occurrence(initial_list):
    unique_nums = []
    number_dict = {}

    for number in initial_list:
        if number not in number_dict:
            number_dict[number] = 1
            unique_nums.append(number)
        else:
            number_dict[number] += 1

    while unique_nums:
        highest_count = 0
        for number in unique_nums:
            current_count = number_dict.get(number)
            if current_count > highest_count:
                current_highest = number
                highest_count = current_count
        print(f"number {current_highest}, total: {highest_count}")
        unique_nums.pop(unique_nums.index(current_highest))
        

def main():
    number_list: list = list(map(int, input("Enter list  of numbers: ").split(' ')))

    sort_by_occurrence(number_list)

if __name__ == "__main__":
    main()