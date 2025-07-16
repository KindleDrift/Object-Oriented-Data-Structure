def main():
    print("*** Minesweeper ***")
    lst_input = []
    input_list = input("Enter input(5x5) : ").split(",")

    for e in input_list:
        lst_input.append([i for i in e.split()])

    print("\n",*lst_input,sep = "\n")
    print("\n",*num_grid(lst_input),sep = "\n")


def num_grid(lst):
    pad_lst = [[0] * 7 for _ in range(7)]

    for i in range(5):
        for j in range(5):
            if lst[i][j] == '#':
                pad_lst[i][j] += 1
                pad_lst[i][j + 1] += 1
                pad_lst[i][j + 2] += 1
                pad_lst[i + 1][j] += 1
                pad_lst[i + 1][j + 2] += 1
                pad_lst[i + 2][j] += 1
                pad_lst[i + 2][j + 1] += 1
                pad_lst[i + 2][j + 2] += 1


    ans_lst = [[0] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(5):
            if lst[i][j] == '#':
                ans_lst[i][j] = '#'
            else:
                ans_lst[i][j] = str(pad_lst[i + 1][j + 1])

    return ans_lst



if __name__ == "__main__":
    main()