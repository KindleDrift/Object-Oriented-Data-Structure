def run_water_flow(list_map, current_pos: tuple, size: tuple, level):
    def is_in_bound(pos_x, pos_y, size):
        if 0 <= pos_x < size[1] and 0 <= pos_y < size[0]:
            return True
        else:
            return False

    pos_y, pos_x = current_pos
    min_level = level

    if isinstance(list_map[pos_y][pos_x], int) and list_map[pos_y][pos_x] <= level:
        min_level = list_map[pos_y][pos_x]
        list_map[pos_y][pos_x] = 'x'
    else:
        return

    if is_in_bound(pos_x - 1, pos_y, size):
        run_water_flow(list_map, (pos_y, pos_x - 1), size, min_level)
    if is_in_bound(pos_x, pos_y + 1, size):
        run_water_flow(list_map, (pos_y + 1, pos_x), size, min_level)
    if is_in_bound(pos_x + 1, pos_y, size):
        run_water_flow(list_map, (pos_y, pos_x + 1), size, min_level)
    if is_in_bound(pos_x, pos_y - 1, size):
        run_water_flow(list_map, (pos_y - 1, pos_x), size, min_level)


def print_map(list_map, current_pos, size):
    pos_y, pos_x = current_pos
    size_y, size_x = size

    if pos_x == size_x - 1:
        if list_map[pos_y][pos_x] == 'x':
            print('0')    
        else:
            print(list_map[pos_y][pos_x])
        if pos_y == size_y - 1:
            return
        else:
            print_map(list_map, (pos_y + 1, 0), size)
    else:
        if list_map[pos_y][pos_x] == 'x':
            print('0', end='')
        else:   
            print(list_map[pos_y][pos_x], end='')
        print_map(list_map, (pos_y, pos_x + 1), size)


def initialize_map(list_map, current_pos, size, init):
    pos_y, pos_x = current_pos
    size_y, size_x = size

    if pos_x == size_x - 1:
        list_map[pos_y].append(int(init[pos_y][pos_x]))
        list_map.append([])
        if pos_y == size_y - 1:
            return
        else:
            initialize_map(list_map, (pos_y + 1, 0), size, init)
    else:
        list_map[pos_y].append(int(init[pos_y][pos_x]))
        initialize_map(list_map, (pos_y, pos_x + 1), size, init)


def main():
    print(" *** Water Flow ***")
    rc, data, starting = input("Input rows,cols/data1,data2,.../start_row,start_col : ").split('/')
    size = tuple(map(int, rc.split(',')))
    numbers = data.split(',')
    start_point = tuple(map(int, starting.split(',')))

    if not (1 <= size[0] <= 9 and 1 <= size[1] <= 9):
        print("Error: Rows and columns must be between 1 and 9")
        return
    
    if not (0 <= start_point[0] < size[0] and 0 <= start_point[1] < size[1]):
        print("Error: Start coordinates are out of grid bounds")
        return

    initial_map = [[]]
    initialize_map(initial_map, (0, 0), size, numbers)
    run_water_flow(initial_map, start_point, size, initial_map[start_point[0]][start_point[1]])
    print_map(initial_map, (0, 0), size)


if __name__ == "__main__":
    main()