def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1 or n == 2:
        return 1
    return fibonacci(n - 2) + fibonacci(n - 1)


def find_min_weight(purity):
    if purity == 1:
        return 1

    prev_min_weight = find_min_weight(purity - 1)
    constant = fibonacci(purity - 1)
    return prev_min_weight + (constant // 2)


def find_purity_one_required(purity, required_weight):
    if required_weight <= 0:
        return -1

    if purity == 1:
        return required_weight

    if required_weight < find_min_weight(purity):
        return -1

    constant = fibonacci(purity - 1)
    max_sum_of_weights = 2 * required_weight + 1 - constant

    weight_min = find_min_weight(purity - 1)
    weight_max = max_sum_of_weights - weight_min

    if weight_max >= weight_min:
        req_1 = find_purity_one_required(purity - 1, weight_min)
        req_2 = find_purity_one_required(purity - 1, weight_max)
        if req_1 != -1 and req_2 != -1:
            return req_1 + req_2

    return -1


def main():
    purity, weight = list(map(int, input("Purity and Weight needed: ").split(' ')))
    print(f"Total weight of used minerals with Purity 1 : {find_purity_one_required(purity, weight)}")

 
if __name__ == "__main__":
    main()
