def recursive_bubble_sort(initial_list: list, list_size) -> None:
    def swap(start, end) -> None:
        if start == end:
            return
        if initial_list[0 + start] > initial_list[1 + start]:
            initial_list[0 + start], initial_list[1 + start] = initial_list[1 + start], initial_list[0 + start]
        swap(start + 1, end)

    if list_size <= 1:
        return
    swap(0, list_size - 1)
    recursive_bubble_sort(initial_list, list_size - 1)
F

def main() -> None:
    initial_list: list = list(map(int, (input("Enter Input : ").split(' '))))

    recursive_bubble_sort(initial_list, len(initial_list))
    print(initial_list)


if __name__ == "__main__":
    main()