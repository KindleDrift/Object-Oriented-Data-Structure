def main():
    secretCode = input("Enter secret code : ")
    print(bon(secretCode))


def bon(w):
    word = w.lower()
    counts = {}

    for char in word:
        if char.isalpha():
            if char in counts:
                counts[char] += 1
            else:
                counts[char] = 1

    score = 0
    for char in counts:
        if counts[char] > 1:
            nth = ord(char) - ord('a') + 1
            score += nth * 4

    return score


if __name__ == "__main__":
    main()