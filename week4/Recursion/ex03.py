def Combination(input_list, answer = []):
    def backtrack(index, path):
        if len(input_list) == index:
            if path:
                answer.append(path)
            return

        backtrack(index + 1, path + [input_list[index]])
        backtrack(index + 1, path)

    backtrack(0, [])


def main():
    numbers = list(map(int, input("Enter Input: ").split()))

    answer = []
    Combination(numbers, answer)

    print(f"Output: {answer}")


if __name__ == "__main__":
    main()

