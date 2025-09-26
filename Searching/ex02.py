def linear_search(books, target_book):
    for i in range(len(books)):
        if books[i] == target_book:
            return i + 1
    else:
        return None


def main():
    print("This is your BOOK!!!")
    books, requests = input("Enter input: ").split('/')

    books_list = []
    for book in books.split():
        books_list.append(book)

    total_cost = 0
    counter = []
    for request in requests.split():
        index = linear_search(books_list, request)
        print(f"Search {request} -> ", end='')
        if index:
            books_list.pop(index - 1)
            books_list.insert(0, request)
            total_cost += index
            print(f"found at {index} move to front ->  {' '.join(books_list)}")
        else:
            index = linear_search(counter, request)
            if index:
                total_cost += 1
                books_list.insert(0, request)
                counter.pop(index - 1)
                print(f"add new book ->  {' '.join(books_list)}")
            else:
                total_cost += len(books_list) + 1
                counter.append(request)
                print(f"not found -> {' '.join(books_list)}")

    print(f"\nFinal books: {' '.join(books_list)}")
    print(f"Total cost: {total_cost}")


if __name__ == "__main__":
    main()