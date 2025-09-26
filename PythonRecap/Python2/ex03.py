class TorKham:
    def __init__(self):
        self.words = []

    def restart(self):
        self.words = []
        return "game restarted"

    def play(self, word):
        if len(self.words) > 0:
            if (word.lower())[:2] != ((self.words[-1]).lower())[-2:]:
                return "game over"
        self.words.append(word)
        print(f"'{word}' -> {self.words}")
        return None



def main():
    torkham = TorKham()

    print("*** TorKham HanSaa ***")

    S = input("Enter Input : ").split(',')

    for word in S:
        if word[0:2] == 'P ':
            status = torkham.play(word.replace('P ', ''))
            if status == "game over":
                print(f"'{word.replace('P ', '')}' -> {status}")
        elif word == 'R':
            print(torkham.restart())
        elif word == 'X':
            break
        else:
            print(f"'{word}' is Invalid Input !!!")
            break


if __name__ == "__main__":
    main()