def is_valid_split(lessons, period, max_period):
    count = 1
    current_sum = 0

    for lesson in lessons:
        if current_sum + lesson <= max_period:
            current_sum += lesson
        else:
            count += 1
            current_sum = lesson
            if count > period:
                return False
    return True


def find_min_max_period(lessons, period):
    low = max(lessons)
    high = sum(lessons)
    
    while (low < high):
        mid = (low + high) // 2
        if is_valid_split(lessons, period, mid):
            high = mid
        else:
            low = mid + 1
    return low


def build_group(lessons, period, max_period, groups=[]):
    current_group = []
    current_sum = 0

    for lesson in lessons:
        if current_sum + lesson <= max_period:
            current_group.append(lesson)
            current_sum += lesson
        else:
            groups.append(current_group)
            current_group = [lesson]
            current_sum = lesson

    if current_group:
        groups.append(current_group)

    while len(groups) < period:
        for i in range(len(groups)):
            if len(groups[i]) > 1:
                first_n = groups[i][0:len(groups) - 2]
                last = groups[i][len(groups) - 2:]
                groups[i] = first_n
                groups.insert(i + 1, last)
                break


def main():
    print("*** CLASS SCHEDULE ***")
    lessons, period = input("Lesson times / periods: ").split('/')

    lessons = list(map(int, lessons.strip().split(' ')))
    period = int(period.strip())

    max_period = find_min_max_period(lessons, period)

    groups = []
    build_group(lessons, period, max_period, groups)
    
    group_sums = [sum(group) for group in groups]
    diff = max(group_sums) - min(group_sums)
    
    print(f"Max period: {max_period}")
    print(f"Diff: {diff}")
    print("Groups:")
    for no, group in enumerate(groups):
        print(f"  Group {no + 1}: {group} → sum = {group_sums[no]}")


if __name__ == "__main__":
    main()