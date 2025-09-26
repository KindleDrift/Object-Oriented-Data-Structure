def main():
    n,s = input("Enter number and shiftcount : ").split()
    print(right_shift(int(n), int(s)))


def right_shift(num, shift):
    return num >> shift


if __name__ == "__main__":
    main()