LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

def print_alphabet_row(index, final_letter):
    print(LETTERS[index], end="")
    if LETTERS[index] != final_letter:
        print_alphabet_row(index + 1, final_letter)
    else:
        print()


def print_alphabet_pyramid(index, dest):
    print_alphabet_row(0, LETTERS[index])
    if LETTERS[index] != dest:
        print_alphabet_pyramid(index + 1, dest)
    else:
        return

    print_alphabet_row(0, LETTERS[index])


def main():
    final_letter = input("Enter input: ").upper()

    print_alphabet_pyramid(0, final_letter)


if __name__ == "__main__":
    main()