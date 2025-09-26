symbol_priority = "CDHS"
number_priority = "23456789TJQKA"


def sort_by_symbol(cards):
    def get_card_weight(card: str):
        return symbol_priority.index(card[0]) * 13 + number_priority.index(card[1])
    for i in range(1, len(cards)):
        current_card = cards[i]
        j = i
        while j > 0 and get_card_weight(current_card) < get_card_weight(cards[j - 1]):
            cards[j] = cards[j - 1]
            j -= 1
        cards[j] = current_card   


def sort_by_number(cards):
    def get_card_weight(card: str):
        return symbol_priority.index(card[0]) + number_priority.index(card[1]) * 4
    for i in range(1, len(cards)):
        current_card = cards[i]
        j = i
        while j > 0 and get_card_weight(current_card) < get_card_weight(cards[j - 1]):
            cards[j] = cards[j - 1]
            j -= 1
        cards[j] = current_card   


def is_valid_card(card: str):
    if len(card) == 2 and card[0] in "CDHS" and card[1] in "23456789TJQKA":
        return True
    else:
        return False 


def main():
    print("Have fun with sort card")
    cards, sort_by = input("Enter Input: ").split('/')
    card_list = []

    
    for card in cards.split(','):
        if card in card_list:
            print(f"Error: Duplicate card found - {card}")
        elif is_valid_card(card):
            card_list.append(card)
        elif card:
            print(f"Error: {card} is an invalid card")

    if not card_list:
        print("No valid cards to sort.")
        return
    else:
        if sort_by == "symbol":
            sort_by_symbol(card_list)
        elif sort_by == "num":
            sort_by_number(card_list)
        else:
            print("No valid cards to sort.")
            return

    print(f"Sorted cards : {' '.join(map(str, card_list))}")

if __name__ == "__main__":
    main()
