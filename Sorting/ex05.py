def get_combination(input_list, r, answer = []):
    def backtrack(index, path):
        if len(path) == r:
            answer.append(path)
            return
        for i in range(index, len(input_list)):
            backtrack(i + 1, path + [input_list[i]])

    backtrack(0, [])


def quick_sort(l):
    q_sort(l, 0, len(l)-1)

def q_sort(l, left, right):
    if left < right: 
        p = partition(l, left, right)
        q_sort(l, left, p - 1)
        q_sort(l, p + 1, right)

def partition(l, left, right):
    if left == right - 1:
        if l[left] > l[right]:
            l[left], l[right] = l[right], l[left]
        return left

    c = (left + right) // 2
    if l[left] < l[c]:
        l[left], l[c] = l[c], l[left]
    if l[right] < l[c]:
        l[c], l[right] = l[right], l[c]
    if l[right] < l[left]:
        l[left], l[right] = l[right], l[left]

    pivot = l[left]
    i, j = left + 1, right
    while i < j:
        while i < right and l[i] <= pivot:
            i += 1
        while j > left and l[j] >= pivot:
            j -= 1
        if i < j:
            l[i], l[j] = l[j], l[i]
    if left is not j:
        l[left], l[j] = l[j], l[left] 
    return j 


def main():
    sum_req, numbers = input("Enter Input : ").split('/')
    sum_req = int(sum_req)

    num_list = []
    for num in numbers.split(' '):
        num_list.append(int(num))

    quick_sort(num_list)

    set_list = []
    for i in range(len(num_list) + 1):
        get_combination(num_list, i, set_list)

    has_answer = False
    for subset in set_list:
        if sum(subset) == sum_req:
            print(subset)
            has_answer = True
    
    if not has_answer:
        print("No Subset")


if __name__ == "__main__":
    main()