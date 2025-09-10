LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

def check_palindrome(text, left, right):
    if left > right:
        return True

    if not text[left].isalnum():
        return check_palindrome(text, left + 1, right)
    elif not text[right].isalnum():
        return check_palindrome(text, left, right - 1)
    else:
        if text[left] == text[right]:
            return check_palindrome(text, left + 1, right - 1)
        else:
            return False


def main():
    print("**Palindrome pretty version!**")
    
    text = input("Enter message : ").upper()

    print(check_palindrome(text, 0, len(text) - 1))


if __name__ == "__main__":
    main()
    