def main():
    size = int(input("Enter Input : "))
    print_yin_yang(size)


def print_yin_yang(size):
    box_size = (2 + size)
    sq = box_size * 2
    yin_yang = [[0] * sq for _ in range(sq)]

    for i in range(box_size):
        for j in range(box_size):
            if i < box_size - j - 1:
                yin_yang[i][j] = '.'
            else:
                yin_yang[i][j] = '#'

    for i in range(box_size):
        for j in range(box_size):
            if i == 0 or j == 0 or i == box_size - 1 or j == box_size - 1:
                yin_yang[i][j + box_size] = '+'
            else:
                yin_yang[i][j + box_size] = '#'

    for i in range(box_size):
        for j in range(box_size):
            if i == 0 or j == 0 or i == box_size - 1 or j == box_size - 1:
                yin_yang[i + box_size][j] = '#'
            else:
                yin_yang[i + box_size][j] = '+'

    for i in range(box_size):
        for j in range(box_size):
            if i < box_size - j:
                yin_yang[i + box_size][j + box_size] = '+'
            else:
                yin_yang[i + box_size][j + box_size] = '.'

    for row in yin_yang:
        print(''.join(str(c) for c in row))


if __name__ == "__main__":
    main()